from typing import Literal

from pydantic import BaseModel, Field


class TicketRequest(BaseModel):
    title: str = Field(
        ...,
        min_length=3,
        max_length=150,
        description="Short title describing the support issue.",
    )
    description: str = Field(
        ...,
        min_length=10,
        max_length=2000,
        description="Detailed description of the support issue.",
    )


class TicketAnalysis(BaseModel):
    priority: Literal["Low", "Medium", "High", "Critical"]
    category: Literal[
        "Access",
        "Application",
        "Hardware",
        "Network",
        "Security",
        "Other",
    ]
    department: Literal[
        "IT Support",
        "Network Operations",
        "Security Operations",
        "Application Support",
    ]
    summary: str = Field(
        ...,
        min_length=10,
        max_length=300,
    )


class TicketRecord(BaseModel):
    id: str
    title: str
    description: str
    priority: str
    category: str
    department: str
    summary: str
    created_at: str