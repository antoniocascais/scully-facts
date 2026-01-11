# Scully Facts - Fact Checker App

## Overview
Web app where users paste text → Perplexity sonar-pro verifies claims → returns verdict with sources.

## Tech Stack
- **Backend**: Python + FastAPI
- **Frontend**: HTML/CSS/JS (nginx)
- **AI**: Perplexity SDK (`perplexityai`) with `sonar-pro` model
- **Config**: `.env` for `PERPLEXITY_API_KEY`
- **Containers**: Docker + docker-compose

## Features (MVP)
- Single text input for claims
- Analyze text as a whole (no claim splitting)
- Simple verdict: TRUE / FALSE / PARTIALLY TRUE / UNVERIFIABLE
- Always display source citations
- Confidence percentage

## API

**POST /check**
```json
// Request
{ "text": "claim to verify" }

// Response
{
  "verdict": "TRUE | FALSE | PARTIALLY TRUE | UNVERIFIABLE",
  "confidence": 85,
  "summary": "Brief explanation",
  "sources": [{ "title": "...", "url": "..." }]
}
```

## Usage
```bash
cp .env.example .env  # add PERPLEXITY_API_KEY
make build && make run
# Open http://localhost:8080
```
