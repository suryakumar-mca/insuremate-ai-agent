from fastapi import FastAPI

from pathlib import Path
from fastapi.staticfiles import StaticFiles

from fastapi.staticfiles import StaticFiles

from app.routes.policy_routes import router as policy_router
from app.routes.quotation_routes import router as quotation_router
from app.routes.claims_routes import router as claims_router
from app.routes.plan_routes import router as plan_router
from app.routes.chat_routes import router as chat_router


app = FastAPI(
    title="InsureMate AI Agent",
    description="AI-powered insurance customer support agent",
    version="1.0.0"
)

app.include_router(policy_router)
app.include_router(quotation_router)
app.include_router(claims_router)
app.include_router(plan_router)
app.include_router(chat_router)


BASE_DIR = Path(__file__).resolve().parent.parent

app.mount(
    "/frontend",
    StaticFiles(directory=BASE_DIR / "frontend", html=True),
    name="frontend"
)

@app.get("/")
def root():
    return {
        "message": "Welcome to InsureMate AI Agent API"
    }