from src.users.schema import UserSchema, LoginSchema
from sqlalchemy.orm import Session
from src.users.model import User
from fastapi import HTTPException
from src.utils.auth import get_hash_password, verify_password, create_access_token

def register_user(body:UserSchema, db: Session):
    user=db.query(User).filter(User.username==body.username).first()
     
    if user:
        raise HTTPException(status_code=400, detail="User with this username already exists")
    
    user=db.query(User).filter(User.email==body.email).first()
    if user:
        raise HTTPException(status_code=400, detail="User with this email already exists")
    
    hash_password=get_hash_password(body.password)

    new_user=User(
        username=body.username,
        email=body.email,
        hash_password=hash_password, 
        is_active=True,
        is_staff=body.is_staff
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    
    return new_user


def login_user(credential:LoginSchema, db:Session):
    
    try:
        user=db.query(User).filter(User.username==credential.username).first()

        if not user:
            raise HTTPException(status_code=401, detail="Invalid username or password")
        
        is_password_valid=verify_password(credential.password,user.hash_password)
        

        if not is_password_valid:
            raise HTTPException(status_code=401,detail="Invalid username or password")
        
        payload={
        "_id":user.id,
        "username":user.username,
        "email":user.email,
        "is_active":user.is_active,
        "is_staff":user.is_staff
        }
        token=create_access_token(payload)
        
        return token
    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))