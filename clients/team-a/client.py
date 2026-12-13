"""
Клиент команды A: вызывает B (POST /eligibility-checks)
URL соседа берётся из NEIGHBOR_URL (по умолчанию http://localhost:8082)
"""
import os
import json
import sys
import httpx
import time

NEIGHBOR_URL = os.environ.get("NEIGHBOR_URL", "http://localhost:8082")
TIMEOUT = 3


def call_eligibility(course_id, cohort_id, learner_id, trace_id):
    headers = {"X-Trace-Id": trace_id, "Content-Type": "application/json"}
    body = {"learnerId": learner_id, "courseId": course_id, "cohortId": cohort_id}
    start = time.time()
    try:
        resp = httpx.post(f"{NEIGHBOR_URL}/eligibility-checks", json=body, headers=headers, timeout=TIMEOUT)
        duration_ms = int((time.time() - start) * 1000)
        return {
            "step": "A→B",
            "status": resp.status_code,
            "body": resp.json() if resp.text else None,
            "traceId": trace_id,
            "durationMs": duration_ms,
        }
    except httpx.TimeoutException:
        return {"step": "A→B", "error": "TIMEOUT", "traceId": trace_id, "timeout": TIMEOUT}
    except Exception as e:
        return {"step": "A→B", "error": str(e), "traceId": trace_id}


if __name__ == "__main__":
    input_data = json.loads(sys.stdin.read())
    result = call_eligibility(
        course_id=input_data["courseId"],
        cohort_id=input_data["cohortId"],
        learner_id=input_data["learnerId"],
        trace_id=input_data.get("traceId", "trace-001"),
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))
