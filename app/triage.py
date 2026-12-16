import re
from app.models import LogTriageRequest, LogTriageResponse


ERROR_KNOWLEDGE_BASE = {
    401: {
        "category": "Authentication Failure",
        "root_cause": "Missing, expired, or malformed Bearer API token in the Authorization header.",
        "fix": "Verify that the API key matches the target environment (sandbox vs. production) and uses the 'Bearer <token>' format.",
        "curl_template": 'curl -X POST "{endpoint}" \\\n  -H "Authorization: Bearer YOUR_VALID_API_KEY" \\\n  -H "Content-Type: application/json"',
    },
    429: {
        "category": "Rate Limit Exceeded",
        "root_cause": "Client exceeded the allowed requests-per-second threshold without backoff.",
        "fix": "Implement exponential backoff with jitter and respect the 'Retry-After' response header.",
        "curl_template": 'curl -i -X POST "{endpoint}" \\\n  -H "Authorization: Bearer YOUR_API_KEY"  # Inspect Retry-After header',
    },
    500: {
        "category": "Upstream Server / Payload Exception",
        "root_cause": "Unhandled server exception, often triggered by unexpected null fields or malformed JSON types.",
        "fix": "Validate request payload schema against API docs and share the X-Request-ID header with engineering.",
        "curl_template": 'curl -v -X POST "{endpoint}" \\\n  -H "Content-Type: application/json" \\\n  -d \'{{"id": "test_123"}}\'',
    },
}


def extract_status_code(raw_log: str) -> int:
    match = re.search(r"\b(400|401|403|404|422|429|500|502|503)\b", raw_log)
    return int(match.group(1)) if match else 500


def analyze_customer_log(payload: LogTriageRequest) -> LogTriageResponse:
    code = extract_status_code(payload.raw_log)
    entry = ERROR_KNOWLEDGE_BASE.get(code, ERROR_KNOWLEDGE_BASE[500])

    sample_curl = entry["curl_template"].format(endpoint=f"https://example.com{payload.endpoint.split()[-1]}")

    customer_draft = (
        f"Hi {payload.customer_name} team,\n\n"
        f"Thank you for sharing the trace for `{payload.endpoint}`. "
        f"We identified an HTTP {code} ({entry['category']}).\n\n"
        f"**Root Cause:** {entry['root_cause']}\n"
        f"**Next Steps:** {entry['fix']}\n\n"
        f"Please test with the sample request below and let us know if the issue persists."
    )

    return LogTriageResponse(
        status_code=code,
        error_category=entry["category"],
        root_cause=entry["root_cause"],
        recommended_fix=entry["fix"],
        sample_curl=sample_curl,
        customer_response_draft=customer_draft,
    )
