import os
import time

from groq import Groq
from dotenv import load_dotenv

from tools.schema_reader import get_database_schema
from tools.sql_validator import validate_sql

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def generate_sql(
    question: str,
    error: str = None,
    previous_sql: str = None
) -> dict:

    schema = get_database_schema()

    prompt = f"""
You are a SQLite SQL expert.

Database Schema:
{schema}

Rules:
1. Generate only SELECT queries.
2. Use only existing tables and columns.
3. Never generate write operations.
4. Return only SQL query.
5. Do not use Markdown code blocks.

User Question:
{question}
"""

    if error:
        prompt += f"""

Previous SQL:
{previous_sql}

Database Error:
{error}

Correct the SQL query according to the error.
"""

    start_time = time.perf_counter()

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    latency = round(time.perf_counter() - start_time, 3)
    usage = response.usage

    sql_query = response.choices[0].message.content.strip()

    print("\n--- TOKEN USAGE ---")
    print("Input Tokens:", usage.prompt_tokens)
    print("Output Tokens:", usage.completion_tokens)
    print("Total Tokens:", usage.total_tokens)
    print("Latency:", latency, "seconds")

    print("\nGenerated SQL:")
    print(sql_query)

    if not validate_sql(sql_query):
        raise ValueError("Generated SQL failed security validation.")

    return {
        "sql": sql_query,
        "input_tokens": usage.prompt_tokens,
        "output_tokens": usage.completion_tokens,
        "total_tokens": usage.total_tokens,
        "latency": latency
    }


if __name__ == "__main__":

    question = "Which city has the most customers?"

    result = generate_sql(question)

    print("\nUser Question:", question)
    print("\nFinal SQL:", result["sql"])
