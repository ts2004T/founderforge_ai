from datetime import datetime
from pydantic import BaseModel, Field


class BlueprintRequest(BaseModel):
    startup_idea: str = Field(..., min_length=10)
    industry: str
    target_audience: str
    business_goal: str


class BlueprintResponse(BaseModel):
    validation: dict
    product: dict
    branding: dict
    marketing: dict


class BlueprintDocument(BlueprintRequest):
    blueprint: BlueprintResponse
    created_at: datetime = Field(default_factory=datetime.utcnow)
