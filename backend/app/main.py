from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import settings

app = FastAPI(
    title="Code Learning Platform API",
    description="Backend for the AI-powered code learning platform",
    version="1.0.0"
)

# CORS Configuration
origins = [
    "http://localhost",
    "http://localhost:3000",
    "http://localhost:8081", # Expo default
    # Add other origins as needed
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Code Learning Platform API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

from .api import api_router
app.include_router(api_router, prefix="/api")
