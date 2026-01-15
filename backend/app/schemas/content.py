from typing import Optional, List
from pydantic import BaseModel, UUID4
from datetime import datetime

class ProgrammingLanguageBase(BaseModel):
    name: str
    slug: str
    description: Optional[str] = None
    icon_url: Optional[str] = None
    difficulty_level: Optional[str] = None
    order_index: Optional[int] = None

class ProgrammingLanguageCreate(ProgrammingLanguageBase):
    pass

class ProgrammingLanguageResponse(ProgrammingLanguageBase):
    id: UUID4
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class FrameworkBase(BaseModel):
    name: str
    slug: str
    description: Optional[str] = None
    icon_url: Optional[str] = None
    category: Optional[str] = None
    difficulty_level: Optional[str] = None
    order_index: Optional[int] = None

class FrameworkCreate(FrameworkBase):
    pass

class FrameworkResponse(FrameworkBase):
    id: UUID4
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True
