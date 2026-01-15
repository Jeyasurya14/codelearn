from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ... import models, schemas
from ...database import get_db

router = APIRouter()

@router.get("/", response_model=List[schemas.CourseResponse])
def read_courses(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    return db.query(models.Course).filter(models.Course.is_active == True).offset(skip).limit(limit).all()

@router.get("/{slug}", response_model=schemas.CourseResponse)
def read_course(
    slug: str,
    db: Session = Depends(get_db),
) -> Any:
    course = db.query(models.Course).filter(models.Course.slug == slug).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course
