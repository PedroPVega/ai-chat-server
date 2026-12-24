from fastapi import APIRouter

monitoring_router = APIRouter()

@monitoring_router.get("/health")
async def ping():
    return {"status": "healthy"}