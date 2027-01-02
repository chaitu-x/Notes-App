from pydantic import BaseModel, ConfigDict, EmailStr
from datetime import datetime

class UserSchema(BaseModel):
    name: str 
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

class LoginSchema(BaseModel):
    email: EmailStr
    password: str