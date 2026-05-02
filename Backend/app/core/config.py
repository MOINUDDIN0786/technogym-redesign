from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "Technogym Python MongoDB Backend"
    ENV: str = "development"
    HOST: str = "0.0.0.0"
    PORT: int = 5000
    MONGO_URI: str = "mongodb://127.0.0.1:27017"
    MONGO_DB: str = "technogym_redesign"
    FRONTEND_URL: str = "http://localhost:5173"

    class Config:
        env_file = ".env"


settings = Settings()
