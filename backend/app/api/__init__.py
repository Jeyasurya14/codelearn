from fastapi import APIRouter
from .v1 import auth, users, content, courses, ai_mentor, leaderboard, payments

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/v1/auth", tags=["auth"])
api_router.include_router(users.router, prefix="/v1/users", tags=["users"])
api_router.include_router(content.router, prefix="/v1/content", tags=["content"])
api_router.include_router(courses.router, prefix="/v1/courses", tags=["courses"])
api_router.include_router(ai_mentor.router, prefix="/v1/ai-mentor", tags=["ai-mentor"])
api_router.include_router(leaderboard.router, prefix="/v1/leaderboard", tags=["leaderboard"])
api_router.include_router(payments.router, prefix="/v1/payments", tags=["payments"])
