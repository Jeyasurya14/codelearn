from typing import Any
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ... import models, schemas
from ...database import get_db
from ...dependencies import get_current_active_user
# import razorpay # Uncomment when key is available

router = APIRouter()

@router.post("/create-order")
def create_order(
    plan_type: str,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_active_user),
) -> Any:
    # client = razorpay.Client(auth=("KEY_ID", "KEY_SECRET"))
    # order = client.order.create(...)
    return {"order_id": "order_dummy_12345", "amount": 99900, "currency": "INR"}

@router.post("/verify-payment")
def verify_payment(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_active_user),
) -> Any:
    # Verify signature
    # Update subscription
    subscription = db.query(models.AISubscription).filter(models.AISubscription.user_id == current_user.id).first()
    if not subscription:
        subscription = models.AISubscription(user_id=current_user.id)
    
    subscription.plan_type = 'premium'
    subscription.queries_limit = 1000
    db.add(subscription)
    db.commit()
    
    return {"status": "success"}
