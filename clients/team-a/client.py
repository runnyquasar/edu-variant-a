"""
Клиент команды A: вызывает B (POST /eligibility-checks)
TODO: реализуйте HTTP-клиент для вызова сервиса B.
URL сервиса B передаётся через NEIGHBOR_URL.
"""
import os
import json
import sys
import httpx

NEIGHBOR_URL = os.environ.get("NEIGHBOR_URL", "")
TIMEOUT = 3


def call_eligibility(course_id, cohort_id, learner_id, trace_id):
    # TODO: реализуйте вызов POST {NEIGHBOR_URL}/eligibility-checks
    print("TODO: implement call to eligibility service", file=sys.stderr)
    return {"error": "not implemented"}


if __name__ == "__main__":
    input_data = json.loads(sys.stdin.read())
    result = call_eligibility(
        course_id=input_data.get("courseId"),
        cohort_id=input_data.get("cohortId"),
        learner_id=input_data.get("learnerId"),
        trace_id=input_data.get("traceId", "trace-001"),
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))
