from datetime import datetime
from sqlalchemy import create_engine, ForeignKey, String, func, Enum
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship,
    sessionmaker,
)

from db_models.db_user import DBUser
from get_db import Base, engine

DATABASE_URL = "postgresql://postgres:123@db:5432/seoul"

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def seed_users():
    sesion = SessionLocal()
    print("Начало добавления тестовых данных")
    try:
        test_users = [
            DBUser(
                username="aboba",
                password="1234",
                fullname="Aboba Bibin",
                gender="male",
                birthdate=datetime(2003, 3, 23),
                family_count=0,
            ),
            DBUser(
                username="kubometr",
                password="12345",
                fullname="Vasiliy Ivanov",
                gender="male",
                birthdate=datetime(2005, 11, 11),
                family_count=0,
            ),
            DBUser(
                username="galina228",
                password="12345",
                fullname="Galina Petrova",
                gender="female",
                birthdate=datetime(1965, 7, 12),
                family_count=5,
            ),
        ]
        sesion.add_all(test_users)
        sesion.commit()
        print("Тестовые данные добавлены")
    except ():
        print("Ошибка при генерации таблиц")


def init_db():
    print("Начало создания таблиц")
    Base.metadata.create_all(bind=engine)
    seed_users()
    print("Конец создания таблиц")


if __name__ == "__main__":
    init_db()
