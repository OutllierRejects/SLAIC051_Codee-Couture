from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    OPENAI_API_KEY: str | None = None

    WFP_API_BASE: str = "https://api.wfp.org/food-prices"
    WFP_API_KEY: str | None = None

    SL_OPEN_DATA_BASE: str = "https://data.gov.lk/api"
    SL_OPEN_DATA_TOKEN: str | None = None

    CBSL_API_BASE: str = "https://api.cbsl.gov.lk"
    CBSL_API_KEY: str | None = None

    WORLD_BANK_API_BASE: str = "https://api.worldbank.org"

    VENDOR_API_MODE: str = "mock"  # or "live"
    VENDOR_KEELLS_BASE: str | None = None
    VENDOR_CARGILLS_BASE: str | None = None
    VENDOR_GLOMARK_BASE: str | None = None

    DATABASE_URL: str = "sqlite+aiosqlite:///./shopping.db"

    APP_ENV: str = "dev"

    class Config:
        env_file = ".env"

settings = Settings()
