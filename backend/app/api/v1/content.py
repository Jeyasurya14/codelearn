from typing import Any, List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ... import models, schemas
from ...database import get_db

router = APIRouter()

@router.get("/languages", response_model=List[schemas.ProgrammingLanguageResponse])
def read_languages(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    return db.query(models.ProgrammingLanguage).filter(models.ProgrammingLanguage.is_active == True).offset(skip).limit(limit).all()

@router.get("/frameworks", response_model=List[schemas.FrameworkResponse])
def read_frameworks(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    return db.query(models.Framework).filter(models.Framework.is_active == True).offset(skip).limit(limit).all()
