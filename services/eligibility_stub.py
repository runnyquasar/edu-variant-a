"""Stub: Service B — Eligibility"""
from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()

@app.get("/healthz")
def healthz(): return {"status": "ok", "service": "eligibility"}

@app.get("/openapi.json")
def openapi(): return app.openapi()

@app.post("/eligibility-checks")
def stub(): return JSONResponse(status_code=501, content={"code": "NOT_IMPLEMENTED"})
