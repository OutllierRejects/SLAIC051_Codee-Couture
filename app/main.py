import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from app.routers.shopping import router as shopping_router

def create_app() -> FastAPI:
    app = FastAPI(
        title="Smart Shopping Assistant API",
        version="1.0.0",
        description="FastAPI backend wrapping crew.py orchestration."
    )

    # CORS config
    origins = [
        "http://localhost:3000",
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:3000",
        # add frontend domains here
    ]
    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Include routes
    app.include_router(shopping_router)

    @app.get("/")
    async def root():
        return {"message": "Smart Shopping Assistant API. See /docs for Swagger UI."}

    return app

app = create_app()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
