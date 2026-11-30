from pydantic_settings import BaseSettings, SettingsConfigDict

# Loads settings from .env; the app fails at startup if a required value is missing
class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env",extra="ignore")

    DB_CONNECTION:str
    SECRET_KEY : str
    ALGORITHM : str
    EXP_TIME : int

settings = Settings()


