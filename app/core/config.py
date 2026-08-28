from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    openai_api_key: str = ""

    elevenlabs_api_key: str = ""

    openai_timeout: float = 10.0

    openai_max_retries: int = 1

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
