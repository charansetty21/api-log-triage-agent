from pydantic import BaseModel, Field

class LogTriageRequest(BaseModel):
    customer_name: str = Field(..., json_schema_extra={"example": "Acme Corp"})
    endpoint: str = Field(..., json_schema_extra={"example": "POST /v1/payments"})
    raw_log: str = Field(..., description="Raw HTTP trace or error log snippet")

class LogTriageResponse(BaseModel):
    status_code: int
    error_category: str
    root_cause: str
    recommended_fix: str
    sample_curl: str
    customer_response_draft: str
