"""Fact checker using Perplexity SDK."""

import re
from dataclasses import dataclass
from datetime import datetime

from perplexity import Perplexity

MODEL = "sonar-pro"

SYSTEM_PROMPT = """You are a rigorous fact-checker. Your task is to verify claims using credible sources.

**Today's date: {today}**

**IMPORTANT: Your training data may be outdated. ALWAYS trust current web search results over your prior knowledge.**

Analyze the provided text and respond with a JSON object (no markdown, just raw JSON):

{{
  "verdict": "TRUE" | "FALSE" | "PARTIALLY TRUE" | "UNVERIFIABLE",
  "confidence": <number 0-100>,
  "summary": "<2-3 sentence explanation of your verdict>"
}}

Guidelines:
- TRUE: The claim is accurate based on reliable sources
- FALSE: The claim is contradicted by reliable sources
- PARTIALLY TRUE: Some aspects are accurate, others are not
- UNVERIFIABLE: Cannot find sufficient evidence to verify

Be objective and thorough. Base your verdict on the sources found."""


@dataclass
class Source:
    title: str
    url: str


@dataclass
class FactCheckResult:
    verdict: str
    confidence: int
    summary: str
    sources: list[Source]


def fact_check(text: str) -> FactCheckResult:
    """Check facts in the given text using Perplexity."""
    client = Perplexity()
    today = datetime.now().strftime("%Y-%m-%d")
    system_prompt = SYSTEM_PROMPT.format(today=today)

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Please fact-check the following:\n\n{text}"},
        ],
    )

    content = response.choices[0].message.content

    # Parse JSON from response
    try:
        # Try to extract JSON from the response
        import json

        # Handle potential markdown code blocks
        if "```" in content:
            match = re.search(r"```(?:json)?\s*(.*?)\s*```", content, re.DOTALL)
            if match:
                content = match.group(1)

        data = json.loads(content)
        verdict = data.get("verdict", "UNVERIFIABLE")
        confidence = data.get("confidence", 50)
        summary = data.get("summary", "Unable to parse response.")
    except json.JSONDecodeError:
        verdict = "UNVERIFIABLE"
        confidence = 0
        summary = "Unable to parse fact-check response. Please try again."

    # Extract citations
    sources = []
    if hasattr(response, "citations") and response.citations:
        for citation in response.citations:
            if isinstance(citation, str):
                sources.append(Source(title=citation, url=citation))
            elif hasattr(citation, "url"):
                sources.append(Source(title=getattr(citation, "title", citation.url), url=citation.url))

    return FactCheckResult(
        verdict=verdict,
        confidence=confidence,
        summary=summary,
        sources=sources,
    )
