"""
Service A — Catalog
Каркас: реализуйте метод GET /courses/{courseCode}/intake по карточке.
"""
from fastapi import FastAPI

app = FastAPI(title="Catalog Service", version="0.1.0")


@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "catalog"}


@app.get("/openapi.json")
def get_openapi():
    return app.openapi()


@app.get("/courses/{course_code}/intake")
def get_intake(course_code: str):
    """
    TODO: реализуйте по карточке команды A.
    """
    pass
