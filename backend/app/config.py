from pydantic_settings import BaseSettings
from decouple import config

class Settings(BaseSettings):
    DATABASE_URL: str = config("DATABASE_URL", default="postgresql://postgres:password@localhost:5432/codelearn_db")
    SECRET_KEY: str = config("SECRET_KEY", default="your-secret-key")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REDIS_URL: str = config("REDIS_URL", default="redis://localhost:6379")
    
    class Config:
        env_file = ".env"

settings = Settings()
