from fastapi import FastAPI

from app.core.config import settings

from app.api.v1.endpoints.projects import router as projects_router

from app.api.v1.endpoints.project_requests import router as project_requests_router

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(projects_router, prefix="/api/v1")

app.include_router(project_requests_router, prefix="/api/v1")

@app.get("/")
def root():
    return {
        "message": "Welcome to ProManage API",
        "status": "running",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
    }