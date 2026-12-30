# UrbanHarvest — Labs audit and local run

**Classification:** Backend-dependent prototype: frontend requests local FastAPI endpoints; no external system integrations.

**Safety/accuracy boundary:** Synthetic farm zones and readings; no hardware integration or real environmental control.

## Changes
- Restored actual Tailwind compilation, pinned tested shared direct dependencies, explicit MotionConfig reduced motion and local-only Vite server.
- Configurable local API URL and visible retry state instead of console-only API errors.
- Removed nonexistent unused Recharts GaugeChart import.
- API uses localhost-only binding, explicit local CORS, and X-Vitharn-Demo synthetic marker; no external side effects.

## Run the demo locally

Frontend: `cd frontend && npm install && npm run dev` (Node 18+; local address 127.0.0.1:5173). Production build: `npm run build`. Frontend uses Tailwind compiled locally; no CDN or tracking needed.

Backend: `cd backend && python -m venv .venv`, activate the environment, install `pip install -r requirements.txt`, then `python main.py`. Local API has synthetic fixtures only. No auth, production database, verified external feeds, or operational service. No real data should be submitted. Frontend accepts VITE_API_URL if a different approved local host is required.

## Verification

- Frontend: `npm run build` with pinned direct React/Vite/Tailwind dependencies, isolated shared dependency directory (not a production lockfile audit). **PASS**: Vite generated dist/index.html and bundled CSS/JS.
- Backend: `pip install -r tests/requirements.txt` from project root after backend deps, then `python tests/test_demo_api.py`. Verified **6 API cases + 2 CORS preflights** against installed Python 3.12 / FastAPI 0.141.1 / Pydantic 2.13.4 / httpx 0.28.1. Pinned legacy backend dependency environment not independently recreated. Test calls use ASGI, no external network or real transactions.
- Browser physical interaction flows, production deployment and real service integrations are unverified.

## Release readiness

Not production-ready. Real integrations, authentication where appropriate, dependency/security review, accessibility and comprehensive acceptance tests, persistence if intended, and domain-specific validation remain required. Do not deploy or expose this prototype as an operational service.
