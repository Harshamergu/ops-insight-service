from fastapi import APIRouter
from app.services.metrics_service import get_cpu_usage, get_memory_usage

router = APIRouter(
    prefix="/metrics",
    tags=["Metrics"]
)

@router.get("/cpu")
def cpu_metrics():
    return {"cpu_usage_percent": get_cpu_usage()}

@router.get("/memory")
def memory_metrics():
    return get_memory_usage()

