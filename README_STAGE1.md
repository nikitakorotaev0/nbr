# NBR Awards — Backend stage 1

Minimal FastAPI backend foundation.

## Files
- `backend/main.py` — API and health endpoint
- `backend/requirements.txt` — runtime dependencies
- `tests/test_health.py` — automated endpoint test
- `requirements-dev.txt` — test dependencies
- `.github/workflows/test-backend.yml` — GitHub Actions workflow

## Health endpoint
`GET /health`

Expected response:
```json
{
  "status": "ok",
  "service": "nbr-awards-api"
}
```

The GitHub Actions workflow runs tests on each push and pull request.
