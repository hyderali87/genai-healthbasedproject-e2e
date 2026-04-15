#!/usr/bin/env bash
set -euo pipefail
uvicorn apps.api-service.app.main:app --reload --port 8080
