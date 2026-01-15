from typing import Optional, List
from pydantic import BaseModel, UUID4, EmailStr
from datetime import datetime

class LeaderboardUser(BaseModel):
    user_id: UUID4
    username: str
    profile_image: Optional[str]
    total_points: int
    rank: Optional[int]
    
    class Config:
        from_attributes = True

class ActivityLogResponse(BaseModel):
    id: UUID4
    action: str
    description: Optional[str]
    points_earned: int
    created_at: datetime
    
    class Config:
        from_attributes = True
