from fastapi import FastAPI, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from .db import engine, Base, get_session
from .schemas import PlanRequest, PlanResponse, OrderRequest, OrderResponse
from .crew.crew import run_planning, run_execution
from .utils.logging import logger

app = FastAPI(title="Smart Shopping Assistant (CrewAI)")

@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    logger.info("DB initialized.")

@app.post("/plan", response_model=PlanResponse)
async def create_plan(req: PlanRequest, session: AsyncSession = Depends(get_session)):
    payload = {
        "items": [i.model_dump() for i in req.shopping_items],
        "budget": req.constraints.budget if req.constraints else None,
        "preferences": req.constraints.model_dump() if req.constraints else {},
        "location": req.location.model_dump() if req.location else None,
    }
    result = await run_planning(payload)

    from .models import ShoppingList, Plan
    sl = ShoppingList(user_id=req.user_id, items=payload["items"], constraints=payload["preferences"], location=payload["location"])
    session.add(sl)
    await session.flush()

    plan = Plan(user_id=req.user_id, shopping_list_id=sl.id, summary=result)
    session.add(plan)
    await session.commit()

    return PlanResponse(plan_id=plan.id, recommendation=result)

@app.post("/order", response_model=OrderResponse)
async def place_order(req: OrderRequest, session: AsyncSession = Depends(get_session)):
    from .models import Plan
    plan = await session.get(Plan, req.plan_id)
    assert plan is not None, "Plan not found"

    execution = await run_execution(plan.summary)

    plan.executed = True
    await session.commit()

    return OrderResponse(order_reference=execution["order_reference"], status=execution["status"])
