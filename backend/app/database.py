from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from backend.app.config import settings


# соединение с базой данных
engine = create_engine(
    settings.database_url,                          # получили database_url
    connect_args={"check_same_thread": False},
)

# фабрика для создания сеесий, делает каждый раз, когда нужно выполнить запрос к базе данных
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# базовый класс для всех моделей
Base = declarative_base()

def get_db():
    db = SessionLocal()     # создаем сессию
    try:                    # делаем попытку передать эту сессию сервису
        yield db
    finally:                #закрываем сессию после завершения процесса
        db.close()

def init_db():
    Base.metadata.create_all(bind=engine) # инициализирует базу данных с помощью engine
