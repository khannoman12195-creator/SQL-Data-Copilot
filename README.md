# SQL Data Copilot

An AI-powered, read-only SQL Data Copilot that converts natural language business questions into SQL queries, executes them securely, and automatically selects suitable charts for data visualization.

## Project Overview

SQL Data Copilot allows users to interact with a business database using simple English questions instead of manually writing SQL queries.

It uses Groq for SQL generation, SQLGlot for SQL validation, LangGraph for workflow orchestration, SQLite for database operations, and Plotly for data visualization.

## Features

- Natural Language to SQL using Groq API
- SQL query validation using SQLGlot
- Read-only SQLite database execution
- Automatic SQL error detection and correction
- LangGraph-based workflow orchestration
- Automatic chart type selection
- Bar charts and line charts using Plotly
- Single-value metric detection
- Streamlit interactive dashboard
- Input and output token tracking
- LLM response latency tracking
- Automated tests using Pytest

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.11.9 | Core programming language |
| Groq API | AI-powered SQL generation |
| LangGraph | Workflow orchestration |
| SQLite | Business database |
| SQLGlot | SQL validation |
| Plotly | Data visualization |
| Streamlit | User interface |
| Pydantic | Structured response validation |
| Pytest | Automated testing |

## Database Structure

The project uses a SQLite business database containing three tables:

- **customers** – Customer information and locations.
- **products** – Product names, categories, prices and stock.
- **orders** – Customer orders, quantities and transaction amounts.

## Project Workflow

1. User enters a question in the Streamlit dashboard.
2. Groq generates an SQL query using the database schema.
3. SQLGlot validates the generated SQL query.
4. SQLite executes the query using a read-only connection.
5. If SQL execution fails, the workflow attempts automatic correction.
6. The chart selector identifies the appropriate visualization.
7. Plotly generates the chart where applicable.
8. Streamlit displays the SQL query, result table, chart and usage details.

## Security

- Only validated SQL queries are allowed.
- Write operations such as INSERT, UPDATE and DELETE are blocked.
- Multiple SQL statements are rejected.
- Database execution uses SQLite read-only mode.
- API credentials are stored in environment variables.

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd SQL-Data-Copilot
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Never upload your actual `.env` file to GitHub.

### 6. Run the application

```bash
streamlit run app.py
```

## Running Tests

Execute the automated test suite:

```bash
python -m pytest -v
```

Current test results: **17 tests passed**.

## Example Questions

Try asking:

- Show customer count by city.
- Show all available products.
- Find the highest-priced product.
- Show total sales by order date.

## Project Structure

```text
SQL-Data-Copilot/
│
├── agents/
│   ├── sql_agent.py
│   └── workflow.py
│
├── database/
│   ├── business.db
│   ├── create_db.py
│   └── schema.sql
│
├── models/
│   └── schemas.py
│
├── tools/
│   ├── chart_selector.py
│   ├── db_executor.py
│   ├── schema_reader.py
│   └── sql_validator.py
│
├── tests/
│   ├── test_chart_selector.py
│   ├── test_db_executor.py
│   └── test_sql_validator.py
│
├── utils/
│   └── token_tracker.py
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Author

**Khan Noman**

GitHub: https://github.com/khannoman12195-creator

Project: SQL Data Copilot
