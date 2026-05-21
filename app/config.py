from pydantic import Field
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    openai_api_key: str = Field(..., alias='OPENAI_API_KEY')
    openai_model: str = Field(default="gpt-4.1-mini", alias="OPENAI_MODEL")

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()