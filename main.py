from fastapi import FastAPI
from app.routers.metrics import router as metrics_router

app = FastAPI(
    title="Ops Insight Service",
    description="Internal Ops service for system health and insights",
    version="1.0.0"
)

app.include_router(metrics_router)

@app.get("/")
def root():
    return {"message": "Ops Insight Service is running"}

@app.get("/health")
def health():
    return {"status": "healthy"}

