"""
Service A — Catalog (готовая реализация)
GET /courses/{courseCode}/intake
"""
import os
import time
from fastapi import FastAPI, Header, HTTPException, Request
from fastapi.responses import JSONResponse

app = FastAPI(title="Catalog Service", version="1.0.0")

# Фикстура: у курса максимум один открытый набор
COURSES = {
    "SYS-API": {"courseId": "course-sys-api", "cohortId": "cohort-2025-q1", "has_open_intake": True},
    "WEB-101": {"courseId": "course-web-101", "cohortId": "cohort-2025-q2", "has_open_intake": False},
}


@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "catalog"}


@app.get("/openapi.json")
def get_openapi():
    return app.openapi()


@app.get("/courses/{course_code}/intake")
def get_intake(
    course_code: str,
    x_trace_id: str = Header(None),
):
    start = time.time()

    if x_trace_id is None:
        raise HTTPException(status_code=422, detail={"code": "MISSING_TRACE_ID"})

    course = COURSES.get(course_code)
    if course is None:
        duration_ms = int((time.time() - start) * 1000)
        return JSONResponse(
            status_code=404,
            content={"code": "COURSE_NOT_FOUND", "traceId": x_trace_id, "durationMs": duration_ms},
        )

    if not course["has_open_intake"]:
        duration_ms = int((time.time() - start) * 1000)
        return JSONResponse(
            status_code=409,
            content={"code": "INTAKE_CLOSED", "traceId": x_trace_id, "durationMs": duration_ms},
        )

    duration_ms = int((time.time() - start) * 1000)
    return {
        "courseId": course["courseId"],
        "cohortId": course["cohortId"],
        "traceId": x_trace_id,
        "durationMs": duration_ms,
    }
