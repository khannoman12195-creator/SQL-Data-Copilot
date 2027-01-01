from pydantic import BaseModel, Field
from typing import Any


class UserQuestion(BaseModel):
    question: str = Field(min_length=1)


class SQLResult(BaseModel):
    success: bool
    sql: str
    columns: list[str] = Field(default_factory=list)
    rows: list[tuple[Any, ...]] = Field(default_factory=list)
    error: str | None = None


class ChartInfo(BaseModel):
    chart_type: str
    x_column: str | None = None
    y_column: str | None = None
    label: str | None = None
    value: Any = None


class CopilotResponse(BaseModel):
    success: bool
    sql: str
    columns: list[str]
    rows: list[tuple[Any, ...]]
    chart_type: str
    chart_spec: dict[str, Any] = Field(default_factory=dict)
    input_tokens: int = 0
    output_tokens: int = 0
    total_tokens: int = 0
    latency: float = 0.0
