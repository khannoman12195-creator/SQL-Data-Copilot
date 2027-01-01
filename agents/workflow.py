from typing import TypedDict, Any

from langgraph.graph import StateGraph, START, END

from agents.sql_agent import generate_sql
from agents.chart_agent import generate_chart
from tools.db_executor import execute_sql
from tools.chart_selector import select_chart
from models.schemas import CopilotResponse


class CopilotState(TypedDict, total=False):
    question: str
    sql: str
    columns: list
    rows: list
    error: str
    attempt: int
    chart: Any
    chart_type: str
    chart_spec: dict
    chart_type: str
    input_tokens: int
    output_tokens: int
    total_tokens: int
    latency: float
    success: bool


def generate_sql_node(state: CopilotState):

    print("\nGenerating SQL...")

    result = generate_sql(state["question"])

    return {
        "sql": result["sql"],
        "input_tokens": result["input_tokens"],
        "output_tokens": result["output_tokens"],
        "total_tokens": result["total_tokens"],
        "latency": result["latency"],
        "attempt": 0
    }


def execute_sql_node(state: CopilotState):

    print("\nExecuting SQL...")

    result = execute_sql(state["sql"])

    if result["success"]:
        return {
            "success": True,
            "columns": result["columns"],
            "rows": result["rows"]
        }

    return {
        "success": False,
        "error": result["error"]
    }


def check_result(state: CopilotState):

    if state["success"]:
        return "generate_chart"

    if state.get("attempt", 0) < 1:
        return "correct_sql"

    return "finish"


def correct_sql_node(state: CopilotState):

    print("\nSQL Error:", state["error"])
    print("\nTrying SQL correction...")

    result = generate_sql(
        state["question"],
        error=state["error"],
        previous_sql=state["sql"]
    )

    return {
        "sql": result["sql"],
        "input_tokens": state.get("input_tokens", 0) + result["input_tokens"],
        "output_tokens": state.get("output_tokens", 0) + result["output_tokens"],
        "total_tokens": state.get("total_tokens", 0) + result["total_tokens"],
        "latency": state.get("latency", 0) + result["latency"],
        "attempt": state.get("attempt", 0) + 1
    }


def generate_chart_node(state: CopilotState):

    print("\nGenerating Chart...")

    chart_info = select_chart(state["columns"], state["rows"])

    chart = generate_chart(
        state["columns"],
        state["rows"]
    )

    if hasattr(chart, "show"):
        chart.show()

    return {
        "chart": chart,
        "chart_type": chart_info["chart_type"],
        "chart_spec": chart_info["chart_spec"]
    }


def finish_node(state: CopilotState):
    return {}


def build_workflow():

    graph = StateGraph(CopilotState)

    graph.add_node("generate_sql", generate_sql_node)
    graph.add_node("execute_sql", execute_sql_node)
    graph.add_node("correct_sql", correct_sql_node)
    graph.add_node("generate_chart", generate_chart_node)
    graph.add_node("finish", finish_node)

    graph.add_edge(START, "generate_sql")
    graph.add_edge("generate_sql", "execute_sql")

    graph.add_conditional_edges(
        "execute_sql",
        check_result,
        {
            "generate_chart": "generate_chart",
            "correct_sql": "correct_sql",
            "finish": "finish"
        }
    )

    graph.add_edge("correct_sql", "execute_sql")
    graph.add_edge("generate_chart", END)
    graph.add_edge("finish", END)

    return graph.compile()


def run_copilot(question: str, test_retry: bool = False):

    app = build_workflow()

    initial_state = {
        "question": question,
        "input_tokens": 0,
        "output_tokens": 0,
        "total_tokens": 0,
        "latency": 0.0,
        "attempt": 0
    }

    if test_retry:
        initial_state["sql"] = "SELECT city FROM wrong_table"
        initial_state["attempt"] = 0

        # Start execution directly to test the correction loop.
        test_graph = StateGraph(CopilotState)

        test_graph.add_node("execute_sql", execute_sql_node)
        test_graph.add_node("correct_sql", correct_sql_node)
        test_graph.add_node("generate_chart", generate_chart_node)
        test_graph.add_node("finish", finish_node)

        test_graph.add_edge(START, "execute_sql")

        test_graph.add_conditional_edges(
            "execute_sql",
            check_result,
            {
                "generate_chart": "generate_chart",
                "correct_sql": "correct_sql",
                "finish": "finish"
            }
        )

        test_graph.add_edge("correct_sql", "execute_sql")
        test_graph.add_edge("generate_chart", END)
        test_graph.add_edge("finish", END)

        app = test_graph.compile()

    final_state = app.invoke(initial_state)

    if not final_state.get("success", False):
        return final_state

    chart = final_state.get("chart")

    response = CopilotResponse(
        success=True,
        sql=final_state["sql"],
        columns=final_state["columns"],
        rows=final_state["rows"],
        chart_type=final_state.get("chart_type", "table"),
        chart_spec=final_state.get("chart_spec", {}),
        input_tokens=final_state.get("input_tokens", 0),
        output_tokens=final_state.get("output_tokens", 0),
        total_tokens=final_state.get("total_tokens", 0),
        latency=round(final_state.get("latency", 0.0), 3)
    )

    return response


if __name__ == "__main__":

    question = "Show customer count by city"

    print("\nFinal Result:")
    print(run_copilot(question))

