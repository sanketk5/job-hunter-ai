from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str
    DEBUG: bool
    DATABASE_URL: str
    SECRET_KEY: str
    LLM_PROVIDER: str
    GROQ_API_KEY: str
    GEMINI_API_KEY: str
    LLM_MODEL: str
    GEMINI_MODEL: str

    class Config:
        env_file = ".env"


settings = Settings()
