# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a FastAPI-based web service designed for deployment on Salad (distributed cloud platform). The project is named "paddleOcr" suggesting it's intended to provide OCR functionality using PaddleOCR, though currently only health check endpoints are implemented.

The service tracks `SALAD_MACHINE_ID` environment variable to identify which machine instance is responding to requests.

## Architecture

**Single-file FastAPI application** (`app.py`):
- Minimal FastAPI app with health/readiness probe endpoints
- All endpoints return the same response structure: `{"message": "...", "salad_machine_id": "..."}`
- No OCR functionality currently implemented

**Health Check Endpoints**:
- `/hello` - Basic greeting endpoint
- `/started` - Startup probe
- `/ready` - Readiness probe
- `/live` - Liveness probe
- `/health` - General health check

These endpoints follow Kubernetes-style health check patterns commonly used in container orchestration.

## Development Commands

**Run locally**:
```bash
pip install -r requirements.txt
uvicorn app:app --host 0.0.0.0 --port 8000
```

**Run with hot reload** (for development):
```bash
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

**Build Docker image**:
```bash
docker build -t paddleocr .
```

**Run Docker container**:
```bash
docker run -p 8000:8000 paddleocr
```

**Set Salad machine ID** (for testing):
```bash
# Windows
set SALAD_MACHINE_ID=test-machine-123
uvicorn app:app --host 0.0.0.0 --port 8000

# Linux/Mac
SALAD_MACHINE_ID=test-machine-123 uvicorn app:app --host 0.0.0.0 --port 8000
```

## Dependencies

The `requirements.txt` file is currently empty. When adding PaddleOCR functionality, you'll need to add:
- `fastapi` - Web framework
- `uvicorn` - ASGI server
- `paddlepaddle` or `paddlepaddle-gpu` - PaddlePaddle framework
- `paddleocr` - OCR library
- Additional dependencies as needed (e.g., `pillow` for image processing)

## Deployment Context

This service is designed for Salad's container-based deployment:
- Uses `SALAD_MACHINE_ID` environment variable for instance identification
- Listens on wildcard host (`*`) and port 8000
- Includes multiple health check endpoints for orchestration
- Uses Python 3.11 slim base image for smaller container size
