from fastapi import APIRouter, Depends, HTTPException
from models.user import User
from sqlalchemy.orm import Session
from get_db import get_db
from db_models.db_user import DBUser

router = APIRouter(prefix="/seoul/v1")


@router.post("/login")
async def login(user: User, db: Session = Depends(get_db)) -> bool:
    db_user = db.query(DBUser).filter(DBUser.username == user.username).first()
    if not db_user:
        raise HTTPException(
            status_code=422, detail="Пароль или имя пользователя неверны"
        )
    if db_user.password == user.password:
        return True
    else:
        raise HTTPException(
            status_code=422, detail="Пароль или имя пользователя неверны"
        )
