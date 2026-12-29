from pathlib import Path

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):

    # Database configuration
    db_host: str = "localhost"
    db_port: int = 5433
    db_name: str
    db_user: str
    db_password: SecretStr

    # JWT configuration
    jwt_secret_key: SecretStr = Field(min_length=32)

    jwt_access_token_expire_minutes: int = Field(
        default=30,
        ge=1,
        le=1440
    )

    jwt_issuer: str = "syncroll"
    jwt_audience: str = "syncroll-api"

    # College ERP (the simulator by default)
    erp_base_url: str = "http://127.0.0.1:9000"
    erp_api_key: SecretStr = SecretStr("dev-erp-key")

    # Attendance percentage below this is reported as a shortage
    attendance_minimum_percent: float = 75.0

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()
