# Automated API Debugging & Log Triage Agent

A post-sales **Customer Engineering** diagnostic service built with **FastAPI** and **Python**. It parses raw customer HTTP error logs, identifies root causes, generates ready-to-run `cURL` reproduction commands, and drafts customer-facing Root Cause Analysis (RCA) responses.

## Business Problem
Post-sales Customer Engineers and Technical Account Managers spend hours manually reading raw customer logs, identifying recurring HTTP status failures (`401`, `429`, `500`), and writing clear explanations for external engineering teams. This tool automates first-pass log triage and standardizes customer communication.

## Architecture
```text
Customer Error Log ─▶ FastAPI (/triage) ─▶ Status & Pattern Parser ─▶ RCA + cURL + Customer Draft
```

## Quickstart Setup
```bash
git clone https://github.com
cd api-log-triage-agent
python3 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```
Open `http://127.0.0` to test the interactive Swagger UI.

## Sample Request & Response
**POST `/triage`**
```json
{
  "customer_name": "Acme Corp",
  "endpoint": "POST /v1/payments",
  "raw_log": "2026-12-16T09:12:44Z [ERROR] POST /v1/payments HTTP/1.1 401 Unauthorized"
}
```

## Running Tests
```bash
pytest -v
```
