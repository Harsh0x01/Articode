from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    host: str = "127.0.0.1"
    port: int = 9124
    model: str = "ollama"
    ollama_model: str = "qwen2.5:7b"
    openai_api_key: str = ""
    anthropic_api_key: str = ""
    litellm_model: str = "ollama/qwen2.5:7b"
    db_path: str = "~/.articode/feedback.db"
    chroma_path: str = "~/.articode/chroma"
    log_level: str = "info"

    model_config = SettingsConfigDict(env_prefix="ARTICODE_", extra="ignore")


settings = Settings()
