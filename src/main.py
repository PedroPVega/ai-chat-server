from fastapi import FastAPI

from src.api import conv_router, inf_router, monitoring_router

print("Launching FastAPI app")

app = FastAPI()

app.include_router(monitoring_router)
app.include_router(conv_router)
app.include_router(inf_router)