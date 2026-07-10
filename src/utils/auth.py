from pwdlib import PasswordHash
import jwt
from typing import Dict
from src.core.config import setting
from datetime import datetime,timedelta,timezone
from fastapi import Request,Depends, HTTPException
from src.db.session import get_db
from sqlalchemy.orm import Session
from src.users.model import User
from jwt.exceptions import InvalidTokenError


passowrd_hash=PasswordHash.recommended()

def get_hash_password(password:str):
    return passowrd_hash.hash(password)

def verify_password(plain_password,hash_password):
    return passowrd_hash.verify(plain_password,hash_password)

def create_access_token(payload:Dict):
    expiry_time=datetime.now(timezone.utc)+timedelta(minutes=setting.EXP_TIME)
    payload["exp"]=expiry_time
    token= jwt.encode(payload,setting.SECRET_KEY,setting.ALGORITHM)
    return token

def verify_token(request : Request, db:Session=Depends(get_db)):
    try:    
        token=request.headers.get("Authorization")
        if not token:
            raise HTTPException(status_code=401,detail="You are unathorized")
        
        token=token.split(" ")[-1]

        is_verified=jwt.decode(token,setting.SECRET_KEY,setting.ALGORITHM)

        user=db.query(User).filter(User.id==is_verified.get("_id")).first()

        if not user:
            raise HTTPException(status_code=401,detail="You are unauthorize")
        
        return user
    
    except InvalidTokenError:
        raise HTTPException(status_code=401,detail="You are unauthorize")
    
def is_admin(cur_user:User=Depends(verify_token)):

    if not cur_user.is_staff:
        raise HTTPException(status_code=403,detail="You are unauthorize")
    return cur_user
    
