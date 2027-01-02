from fastapi import APIRouter, Depends, status
from src.users import controller
from src.users.dtos import UserSchema, UserResponse, LoginSchema
from src.utils.db import get_db
from sqlalchemy.orm import Session

users_routes = APIRouter(prefix="/users")

# REGISTER
@users_routes.post("/register", status_code=status.HTTP_201_CREATED, response_model=UserResponse)
def register(body:UserSchema, db:Session = Depends(get_db)):
    return controller.register(body, db)

# LOGIN
@users_routes.post("/login", status_code=status.HTTP_200_OK, response_model=UserResponse)
def login_user(body:LoginSchema, db:Session = Depends(get_db)):
    return controller.login_user(body, db)