from typing import Optional
from pydantic import BaseModel, EmailStr, UUID4
from datetime import datetime

# Token Schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: Optional[str] = None

# User Schemas
class UserBase(BaseModel):
    email: EmailStr
    username: str

class UserCreate(UserBase):
    password: str
    full_name: Optional[str] = None

class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None
    username: Optional[str] = None
    profile_image: Optional[str] = None

class UserResponse(UserBase):
    id: UUID4
    full_name: Optional[str]
    organization: Optional[str] = None # Placeholder if needed
    profile_image: Optional[str]
    is_active: bool
    role: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class UserLogin(BaseModel):
    email: EmailStr
    password: str
