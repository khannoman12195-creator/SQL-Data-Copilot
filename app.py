import streamlit as st
import pandas as pd

from agents.workflow import run_copilot


st.set_page_config(
    page_title="SQL Data Copilot",
    page_icon="??",
    layout="wide"
)

st.title("?? SQL Data Copilot")
st.write("Ask questions about your business database in simple English.")

question = st.text_input(
    "Ask your database",
    placeholder="Example: Show customer count by city"
)

if st.button("Generate Answer"):

    if not question.strip():
        st.warning("Please enter a question.")

    else:
        with st.spinner("Analyzing your question..."):

            try:
                response = run_copilot(question)

                if response.success:

                    st.success("Query executed successfully!")

                    st.subheader("Generated SQL")
                    st.code(response.sql, language="sql")

                    st.subheader("Result Table")

                    df = pd.DataFrame(
                        response.rows,
                        columns=response.columns
                    )

                    st.dataframe(df, use_container_width=True)

                    st.subheader("Chart")

                    if response.chart_type in ["bar", "line"]:
                        from agents.chart_agent import generate_chart

                        chart = generate_chart(
                            response.columns,
                            response.rows
                        )

                        if hasattr(chart, "to_dict"):
                            st.plotly_chart(
                                chart,
                                use_container_width=True
                            )

                    else:
                        st.metric(
                            response.columns[0],
                            response.rows[0][0]
                        )

                    st.subheader("Usage Details")

                    col1, col2, col3, col4 = st.columns(4)

                    col1.metric("Input Tokens", response.input_tokens)
                    col2.metric("Output Tokens", response.output_tokens)
                    col3.metric("Total Tokens", response.total_tokens)
                    col4.metric("LLM Latency", f"{response.latency}s")

                else:
                    st.error("Query could not be completed.")

            except Exception as error:
                st.error(f"Error: {error}")

