from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ... import models, schemas
from ...database import get_db
from ...dependencies import get_current_active_user

router = APIRouter()

@router.post("/query", response_model=schemas.AIQueryResponse)
def query_ai_mentor(
    query_in: schemas.AIQueryCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_active_user),
) -> Any:
    # TODO: Integrate with OpenAI/Anthropic
    # For now, return dummy response
    
    # Check subscription limits
    subscription = db.query(models.AISubscription).filter(models.AISubscription.user_id == current_user.id).first()
    if not subscription:
        # Create free subscription if none exists
        subscription = models.AISubscription(user_id=current_user.id)
        db.add(subscription)
        db.commit()
    
    if subscription.queries_used >= subscription.queries_limit:
        raise HTTPException(status_code=402, detail="Query limit reached. Please upgrade to premium.")
    
    # Simulate AI response
    response_text = f"This is a simulated AI response to: {query_in.query}"
    
    # Log query
    query_log = models.AIQueryLog(
        user_id=current_user.id,
        subscription_id=subscription.id,
        query_text=query_in.query,
        response_text=response_text,
        tokens_used=10 # Dummy
    )
    db.add(query_log)
    
    # Update usage
    subscription.queries_used += 1
    db.add(subscription)
    db.commit()
    db.refresh(query_log)
    
    return query_log

@router.get("/subscription", response_model=schemas.AISubscriptionResponse)
def get_subscription(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_active_user),
) -> Any:
    subscription = db.query(models.AISubscription).filter(models.AISubscription.user_id == current_user.id).first()
    if not subscription:
         subscription = models.AISubscription(user_id=current_user.id)
         db.add(subscription)
         db.commit()
         db.refresh(subscription)
    return subscription
