from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    MONGO_CONNECTION_URI: str
    MONGO_HOST: str
    MONGO_USER: str
    MONGO_APP_NAME: str
    MONGO_PASSWORD: str
    MONGO_DATABASE: str

    AUTH_TOKEN_EXPIRY: int = 36000

    JWT_SECRET: str
    JWT_ALGORITHM: str = "HS256"

    FRONTEND_URL: str
    ENVIRONMENT: str

    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8',
    )

settings = Settings()
