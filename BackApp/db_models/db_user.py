from datetime import datetime
from sqlalchemy import String, Enum
from sqlalchemy.orm import Mapped, mapped_column
from get_db import Base


class DBUser(Base):
    """Класс отображающий структуру User для БД"""

    __tablename__ = "Users"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_type_id: Mapped[int] = mapped_column(default=0)
    username: Mapped[str] = mapped_column(String(100), unique=True)
    password: Mapped[str] = mapped_column(String(30))
    fullname: Mapped[str] = mapped_column(String(100))
    gender: Mapped[str] = mapped_column(String[100], default="male")
    birthdate: Mapped[datetime] = mapped_column()
    family_count: Mapped[int] = mapped_column(default=0)
