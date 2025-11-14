from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    MONGODB_URL: str = "mongodb://localhost:27017"
    MONGODB_DB: str = "geoapp"
    JWT_SECRET: str = "supersecret"
    JWT_ALG: str = "HS256"

    class Config:
        env_file = ".env"  # ← обязательно!

# ⚠️ вот это — ключевая строчка, без неё будет ImportError
settings = Settings()
