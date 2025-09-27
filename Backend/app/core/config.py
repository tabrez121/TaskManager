from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Task Manager API"
    SECRET_KEY: str = "replace-this-with-a-secure-random-string"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60*24  # 1 day
    DATABASE_URL: str = "sqlite:///./tasks.db"

    class Config:
        env_file = ".env"

settings = Settings()
