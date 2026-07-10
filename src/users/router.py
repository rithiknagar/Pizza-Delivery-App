from fastapi import APIRouter, Depends
from src.db.session import get_db
from src.users.schema import UserSchema,UserResponseSchema, LoginSchema
from sqlalchemy.orm import Session
from src.users.repository import register_user,login_user
from fastapi import status

user_router=APIRouter(prefix="/user",tags=["User"])

@user_router.post("/signup",response_model=UserResponseSchema, status_code=status.HTTP_201_CREATED)
def signup(data:UserSchema, db:Session=Depends(get_db)):
    return register_user(data,db)

@user_router.post("/login", status_code=status.HTTP_200_OK)
def login(data:LoginSchema, db:Session=Depends(get_db)):
    return login_user(data,db)