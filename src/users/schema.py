from pydantic import BaseModel, EmailStr, ConfigDict

class UserSchema(BaseModel):
    username:str
    email: EmailStr
    password:str
    is_staff:bool=False

class UserResponseSchema(BaseModel):
    id:int
    username:str
    email: EmailStr
    is_active:bool
    is_staff:bool=False

    model_config=ConfigDict(from_attributes=True)

class LoginSchema(BaseModel):
    username:str
    password:str