from pydantic_settings import BaseSettings
from pathlib import Path
import os


class Settings(BaseSettings):
    DB_USER: str
    DB_PASSWORD: str
    DB_HOST: str
    DB_PORT: int
    DB_NAME: str
    SECRET_KEY: str

    class Config:
        # Point env_file to backend/.env so settings load when running from repo root
        env_file = str(Path(__file__).resolve().parent.parent / ".env")

settings = Settings()