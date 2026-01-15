from typing import Any, List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import desc
from ... import models, schemas
from ...database import get_db

router = APIRouter()

@router.get("/", response_model=List[schemas.LeaderboardUser])
def get_leaderboard(
    db: Session = Depends(get_db),
    limit: int = 50,
) -> Any:
    leaderboard = db.query(models.UserPoints).order_by(desc(models.UserPoints.total_points)).limit(limit).all()
    
    results = []
    for entry in leaderboard:
        user = db.query(models.User).get(entry.user_id)
        if user:
            results.append({
                "user_id": user.id,
                "username": user.username,
                "profile_image": user.profile_image,
                "total_points": entry.total_points,
                "rank": entry.rank
            })
    return results
