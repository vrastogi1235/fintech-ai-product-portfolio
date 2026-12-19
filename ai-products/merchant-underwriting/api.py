"""HTTP wrapper and demo page. Run: uvicorn api:app, then open http://127.0.0.1:8000

The model trains at first use on synthetic data (20,000 merchants, seed 21).
Region is not an input: the model never sees it.
"""
from functools import cache
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from generate import generate
from underwriter import Underwriter

app = FastAPI(title="Merchant underwriting (synthetic data)")


@cache
def get_underwriter():
    return Underwriter().fit(generate(20_000, 21))


class Merchant(BaseModel):
    tenure_months: int = Field(ge=0)
    avg_monthly_revenue: float = Field(gt=0)
    volatility: float = Field(ge=0, le=1)
    trend: float
    refund_rate: float = Field(ge=0, le=1)
    dispute_rate: float = Field(ge=0, le=1)


@app.get("/")
def demo():
    return FileResponse(Path(__file__).with_name("demo.html"))


@app.post("/decide")
def decide(m: Merchant):
    try:
        return get_underwriter().decide(m.model_dump())
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
