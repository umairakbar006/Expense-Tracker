from pydantic import BaseModel, EmailStr, Field, ConfigDict
from datetime import datetime

class UserCreate (BaseModel):
    email: EmailStr
    password: str= Field(min_length= 8)


class UserOut(BaseModel):
    model_config= ConfigDict(from_attributes= True)
    id: int
    email: EmailStr
    created_at: datetime

class Token (BaseModel):
    access_token: str
    token_type: str
    
    
    

