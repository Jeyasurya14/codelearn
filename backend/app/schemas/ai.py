from typing import Optional, List
from pydantic import BaseModel, UUID4
from datetime import datetime

class AIQueryBase(BaseModel):
    query: str
    language: Optional[str] = None
    context: Optional[str] = None

class AIQueryCreate(AIQueryBase):
    pass

class AIQueryResponse(BaseModel):
    id: UUID4
    query_text: str
    response_text: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class AISubscriptionResponse(BaseModel):
    id: UUID4
    plan_type: str
    queries_used: int
    queries_limit: int
    status: str
    expires_at: Optional[datetime]
    
    class Config:
        from_attributes = True
