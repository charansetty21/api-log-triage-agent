from fastapi import FastAPI
from app.models import LogTriageRequest, LogTriageResponse
from app.triage import analyze_customer_log

app = FastAPI(
    title="Customer Engineering Log Triage API",
    description="Post-sales diagnostic tool for triaging API logs and generating customer RCAs.",
    version="0.1.0",
)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/triage", response_model=LogTriageResponse)
def triage_log(request: LogTriageRequest):
    return analyze_customer_log(request)
