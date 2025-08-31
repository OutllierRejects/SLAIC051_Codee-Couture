import pytest
from src.crew.crew import run_planning

@pytest.mark.asyncio
async def test_plan_flow():
    payload = {
        "items": [
            {"name": "milk", "quantity": 2, "unit": "L"},
            {"name": "rice", "quantity": 5, "unit": "kg"},
        ],
        "budget": 5000,
        "preferences": {"preferred_brands": ["Anchor"]},
        "location": {"lat": 6.9271, "lon": 79.8612},
    }
    result = await run_planning(payload)
    assert "lines" in result
    assert result["total"] >= 0
