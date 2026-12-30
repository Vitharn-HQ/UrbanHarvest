"""Synthetic local API smoke tests. No network or production data."""
import asyncio
import importlib.util
import json
from pathlib import Path

import httpx

source = Path(__file__).resolve().parents[1] / "backend/main.py"
spec = importlib.util.spec_from_file_location("labs_demo_api", source)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
CASES = json.loads("[[\"GET\",\"/\",null,200],[\"GET\",\"/zones\",null,200],[\"GET\",\"/sensors\",null,200],[\"GET\",\"/alerts\",null,200],[\"GET\",\"/growth/1\",null,200],[\"POST\",\"/control\",{\"zone_id\":1,\"parameter\":\"temperature\",\"value\":22},200]]")

async def main():
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=module.app), base_url="http://testserver") as client:
        for method, path, body, expected_status in CASES:
            response = await client.request(method, path, json=body)
            assert response.status_code == expected_status, (method, path, response.status_code, response.text)
            assert response.headers.get("X-Vitharn-Demo") == "synthetic"
            response.json()
            print("PASS", method, path, expected_status)
        allowed = await client.options("/", headers={"Origin":"http://127.0.0.1:5173", "Access-Control-Request-Method":"GET"})
        assert allowed.status_code == 200
        rejected = await client.options("/", headers={"Origin":"https://example.invalid", "Access-Control-Request-Method":"GET"})
        assert rejected.status_code == 400
        print("PASS CORS local allow / remote reject")

    print("PASS 6 API cases + 2 CORS preflights")

if __name__ == "__main__":
    asyncio.run(main())
