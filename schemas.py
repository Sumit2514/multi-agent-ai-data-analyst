
from pydantic import BaseModel, Field
from typing import Literal


class ChurnAssessment(BaseModel):
    risk_score: int = Field(ge=0, le=100)
    risk_level: Literal["Low", "Medium", "High"]
    reasoning: str
    key_risk_factors: list[str]
    positive_factors: list[str]


class EarlyWarning(BaseModel):
    warning_status: Literal["No Warning", "Monitor", "Critical"]
    warning_signals: list[str]
    explanation: str


class RetentionPlan(BaseModel):
    priority: Literal["Low", "Medium", "High"]
    recommended_actions: list[str]
    customer_message: str
    expected_business_impact: str


class FinalAnalysis(BaseModel):
    executive_summary: str
    risk_score: int = Field(ge=0, le=100)
    risk_level: Literal["Low", "Medium", "High"]
    early_warning_status: Literal[
        "No Warning", "Monitor", "Critical"
    ]
    retention_priority: Literal["Low", "Medium", "High"]
    final_recommendations: list[str]
