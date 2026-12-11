from fastapi import APIRouter,APIRouter
import os

base_router = APIRouter()


@base_router.get("/")

async def welcome_message():
    app_name = os.getenv("APP_NAME")
    app_version = os.getenv("APP_VERSION")
    return {
        "message": "Welcome to the FastAPI application!",
        "app_name": app_name,
        "app_version": app_version
    }