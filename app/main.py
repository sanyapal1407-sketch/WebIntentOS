from app.routes.intent import router as intent_router
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

ALLOWED_ORIGINS = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:5174",
    "http://127.0.0.1:5174",
]

app = FastAPI(
    title="WebIntentOS API",
    description="Intent-based web navigation and automation backend",
    version="1.0.0",
)

# Allow the Vite React frontend to communicate with this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(intent_router, prefix="/api", tags=["Intent"])

@app.get("/")
def home():
    return {
        "message": "Welcome to WebIntentOS",
        "status": "Backend is running",
    }


@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "application": "WebIntentOS",
        "backend": "FastAPI",
    }