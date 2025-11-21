from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "FastAPI Shop" # любое название приложения
    debug: bool = True # значение True позволяет видеть ошибки при заохде на сайт (используется при разработке)
    database_uri: str = "sqlite:///./shop.db" # ссылка на базу данных
    cors_origins: list = [              # пути, откуда будут приниматься backend запросы
        "http://localhost:5173",        # фронт
        "http://localhost:3000",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:3000",
    ]
    static_dir: str = "static"          # папка статики
    images_dir: str = "static/images"   # папка, где будут храниться изображения

    class Config:
        env_file = ".env"

settings = Settings()                   # настройки в переменную