from fastapi import APIRouter
from app.api import student_api, tutor_api, subjec_api

api_router = APIRouter()

api_router.include_router(student_api.router)
api_router.include_router(tutor_api.router)
api_router.include_router(subjec_api.router)