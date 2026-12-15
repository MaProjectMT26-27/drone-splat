from fastapi import FastAPI

from app.transmission.routes import transmission_router

app = FastAPI()

app.include_router(transmission_router, prefix="/ws")
