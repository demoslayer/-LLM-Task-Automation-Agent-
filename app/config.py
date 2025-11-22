from pydantic import BaseSettings

class Settings(BaseSettings):
    openai_api_key: str
    chroma_dir: str = "./chroma_store"
    database_url: str = "sqlite:///./tasks.db"

    email_imap_host: str | None = None
    email_imap_user: str | None = None
    email_imap_password: str | None = None

    crm_base_url: str | None = None
    crm_api_key: str | None = None

    class Config:
        env_file = ".env"

settings = Settings()
