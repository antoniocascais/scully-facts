# Scully Facts

Fact-checker web app powered by Perplexity AI's sonar-pro model. Paste any claim, get a verdict with sources.

**Try it:** https://scully.acascais.com

## Features

- Verdict: TRUE / FALSE / PARTIALLY TRUE / UNVERIFIABLE
- Confidence score with visual indicator
- Source citations with links
- Export results to Markdown

## Architecture

```
┌──────────────┐      ┌──────────────┐      ┌──────────────┐
│   Browser    │      │   Frontend   │      │   Backend    │
│              │─────▶│    nginx     │─────▶│   FastAPI    │
│              │ :8080│   (static)   │ /api │  (uvicorn)   │
└──────────────┘      └──────────────┘      └──────┬───────┘
                                                   │
                                                   ▼
                                           ┌──────────────┐
                                           │  Perplexity  │
                                           │     API      │
                                           │  (sonar-pro) │
                                           └──────────────┘
```

## Quick Start

```bash
# Set your API key
cp .env.example .env
# Edit .env with your PERPLEXITY_API_KEY

# Build and run
make build && make run

# View logs
make logs

# Stop
make stop
```

App runs at http://localhost:8080

## Tech Stack

- **Backend**: Python, FastAPI, Perplexity SDK
- **Frontend**: HTML/CSS/JS
- **Infrastructure**: Docker (nginx-unprivileged + python:3.11-slim)
