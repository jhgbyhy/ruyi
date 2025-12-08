from pydantic_settings import BaseSettings, SettingsConfigDict



class Settings(BaseSettings):

    project_name: str = "Ruyi-Agent"

    version: str = "0.1.0"
    db_host: str = "localhost"
    db_port: int = 5432
    db_user: str = "ruyi"
    password: str = "ruyi123"
    db_name: str = "ruyidb"

    model_config = SettingsConfigDict(env_file=".env")



settings = Settings()


TORTOISE_CONFIG = {
    "connections": {
        "default": {
            "engine": "tortoise.backends.asyncpg",
            "credentials": {
                "host": settings.db_host,
                "port": settings.db_port,
                "user": settings.db_user,
                "password": settings.password,
                "database": settings.db_name,
            }
        }},
    "apps": {
        "models": {
            "models": ["app.models", "aerich.models"],
            "default_connection": "default",
        }
    },
    'use_tz': False,
    'timezone': 'Asia/Shanghai'
}
