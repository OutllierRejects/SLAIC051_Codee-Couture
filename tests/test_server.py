import pytest
from httpx import AsyncClient
from src.server import app

@pytest.mark.asyncio
async def test_plan_endpoint():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        r = await ac.post("/plan", json={
            "user_id": 1,
            "input_mode": "text",
            "shopping_items": [
                {"name": "milk", "quantity": 2, "unit": "L"}
            ],
            "constraints": {"budget": 1000},
            "location": {"lat": 6.9, "lon": 79.8}
        })
        assert r.status_code == 200
        data = r.json()
        assert "plan_id" in data
        assert "recommendation" in data
