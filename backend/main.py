"""FastAPI backend for Scully Facts."""

import logging

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

from fact_checker import fact_check, FactCheckResult

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Scully Facts", description="Fact checker powered by Perplexity")

# CORS: Allow all origins for local dev. For production, restrict to specific domains:
# allow_origins=["https://yourdomain.com"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["POST", "GET"],
    allow_headers=["Content-Type"],
)


class CheckRequest(BaseModel):
    text: str


class SourceResponse(BaseModel):
    title: str
    url: str


class CheckResponse(BaseModel):
    verdict: str
    confidence: int
    summary: str
    sources: list[SourceResponse]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/check", response_model=CheckResponse)
def check_facts(request: CheckRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")

    try:
        result: FactCheckResult = fact_check(request.text)
        return CheckResponse(
            verdict=result.verdict,
            confidence=result.confidence,
            summary=result.summary,
            sources=[SourceResponse(title=s.title, url=s.url) for s in result.sources],
        )
    except Exception:
        logger.error("Fact check failed for request")
        raise HTTPException(status_code=500, detail="An error occurred while processing your request")
