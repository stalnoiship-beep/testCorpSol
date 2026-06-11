from pydantic import BaseModel, Field
from datetime import datetime


class User(BaseModel):
    """Класс отображающий структуру User для json посылок с фронта"""

    is_employee: bool = True
    username: str = Field(max_length=30)
    password: str = Field(max_length=30)
    fullname: str = Field(max_length=100, default="")
    gender: str = Field(max_length=100, default="male")
    birthdate: datetime = datetime(2000, 1, 12)
    family_count: int = Field(default=0)
