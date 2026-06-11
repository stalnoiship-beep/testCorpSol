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


@router.post("/register")
async def register(user: User, db: Session = Depends(get_db)):
    new_db_user = DBUser(
        username=user.username,
        password=user.password,
        fullname=user.fullname,
        gender=user.gender,
        birthdate=user.birthdate,
        family_count=user.family_count,
    )
    db.add(new_db_user)
    db.commit()
    db.refresh(new_db_user)
    return await get_json_user_from_db_user(new_db_user)


async def get_json_user_from_db_user(db_user: DBUser):
    json_user = User(
        username=db_user.username,
        password=db_user.password,
        fullname=db_user.fullname,
        gender=db_user.gender,
        birthdate=db_user.birthdate,
        family_count=db_user.family_count,
    )
    return json_user
