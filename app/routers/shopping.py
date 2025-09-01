from fastapi import APIRouter, UploadFile, File
import os
import shutil
import asyncio

from crew import process_user_input, run_execution
from app.models.shopping_models import UserInput, ItemInput

router = APIRouter(prefix="/shopping", tags=["shopping"])

@router.post("/process")
async def process_input(user_input: UserInput):
    items = [{"name": i.name, "quantity": i.quantity, "unit": i.unit} for i in user_input.items] if user_input.items else None
    result = await process_user_input(text=user_input.text, item_list=items)
    return {"status": "success", "data": result}

@router.post("/process-image")
async def process_image(file: UploadFile = File(...)):
    file_location = f"uploads/{file.filename}"
    os.makedirs("uploads", exist_ok=True)
    with open(file_location, "wb") as f:
        shutil.copyfileobj(file.file, f)
    result = await process_user_input(image_path=file_location)
    return {"status": "success", "data": result}

@router.post("/execute")
async def execute_order(plan: dict):
    result = await run_execution(plan.get("plan", []))
    return {"status": "success", "data": result}
