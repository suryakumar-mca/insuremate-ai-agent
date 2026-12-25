from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import RedirectResponse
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

# Register API routes
app.include_router(policy_router)
app.include_router(quotation_router)
app.include_router(claims_router)
app.include_router(plan_router)
app.include_router(chat_router)


# Serve frontend files
BASE_DIR = Path(__file__).resolve().parent.parent

app.mount(
    "/frontend",
    StaticFiles(directory=BASE_DIR / "frontend", html=True),
    name="frontend"
)


# Redirect root URL to frontend
@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/frontend/", status_code=302)