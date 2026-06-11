from pydantic import BaseModel, Field
from datetime import datetime


class User(BaseModel):
    """Класс отображающий структуру User для json посылок с фронта"""

    __tablename__ = "Users"
    is_employee: bool = True
    username: str = Field(max_length=30)
    password: str = Field(max_length=30)
    fullname: str = Field(max_length=100)
    gender: str = Field(max_length=100, default="male")
    birthdate: datetime
    family_count: int = Field(default=0)
