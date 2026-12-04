"""HTTP wrapper around the retry model. Run: uvicorn api:app, then open http://127.0.0.1:8000

The model trains at first use on synthetic data (50,000 rows, seed 7).
"""
from functools import cache
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from generate import generate
from model import RetryModel

app = FastAPI(title="Payment retry advisor (synthetic data)")


@cache
def get_model():
    return RetryModel().fit([r for r in generate(50_000, 7) if r["status"] == "failed"])


class FailedPayment(BaseModel):
    rail: Literal["card", "upi"]
    failure_class: str
    amount_inr: float = Field(gt=0)
    hour: int = Field(ge=0, le=23)


@app.get("/")
def demo():
    return FileResponse(Path(__file__).with_name("demo.html"))


@app.get("/health")
def health():
    return {"ok": True}


@app.post("/advise")
def advise(p: FailedPayment):
    try:
        return get_model().decide(p.model_dump())
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
