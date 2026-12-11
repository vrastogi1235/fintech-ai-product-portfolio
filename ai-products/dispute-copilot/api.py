"""HTTP wrapper and demo page. Run: uvicorn api:app, then open http://127.0.0.1:8000

The model trains at first use on synthetic data (20,000 disputes, seed 11).
"""
from functools import cache
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from copilot import Copilot
from generate import CHECKLIST, generate

app = FastAPI(title="Dispute evidence copilot (synthetic data)")


@cache
def get_copilot():
    return Copilot().fit(generate(20_000, 11))


class Dispute(BaseModel):
    reason: str
    amount_usd: float = Field(gt=0)
    evidence: list[str] = []


@app.get("/")
def demo():
    return FileResponse(Path(__file__).with_name("demo.html"))


@app.get("/schema")
def schema():
    return {reason: list(items) for reason, items in CHECKLIST.items()}


@app.post("/advise")
def advise(d: Dispute):
    try:
        return get_copilot().advise(d.reason, d.amount_usd, d.evidence)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
