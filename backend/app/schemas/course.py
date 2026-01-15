from typing import Optional, List
from pydantic import BaseModel, UUID4
from datetime import datetime
from decimal import Decimal

class CourseBase(BaseModel):
    title: str
    slug: str
    description: str
    thumbnail_url: Optional[str] = None
    instructor: Optional[str] = None
    duration_hours: Optional[int] = None
    difficulty_level: Optional[str] = None
    price: int = 0
    discount_percentage: int = 0
    is_featured: bool = False

class CourseCreate(CourseBase):
    pass

class CourseResponse(CourseBase):
    id: UUID4
    is_active: bool
    enrollment_count: int
    rating: Decimal
    created_at: datetime
    
    class Config:
        from_attributes = True

class LessonBase(BaseModel):
    title: str
    content: str
    video_url: Optional[str] = None
    duration_minutes: Optional[int] = None

class LessonResponse(LessonBase):
    id: UUID4
    module_id: UUID4
    order_index: Optional[int]
    
    class Config:
        from_attributes = True
