from fastapi import FastAPI
from routers import users

seoul_app = FastAPI()

seoul_app.include_router(users.router)
