import uuid
from sqlalchemy import Column, String, Boolean, DateTime, func, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from ..database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String(255), unique=True, nullable=False, index=True)
    username = Column(String(100), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=True)
    profile_image = Column(Text, nullable=True)
    role = Column(String(20), default='user')  # 'user' or 'admin'
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    progress = relationship("UserProgress", back_populates="user", cascade="all, delete")
    ai_subscription = relationship("AISubscription", back_populates="user", uselist=False, cascade="all, delete")
    ai_logs = relationship("AIQueryLog", back_populates="user", cascade="all, delete")
    enrollments = relationship("UserEnrollment", back_populates="user", cascade="all, delete")
    points = relationship("UserPoints", back_populates="user", uselist=False, cascade="all, delete")
    activity_logs = relationship("ActivityLog", back_populates="user", cascade="all, delete")
    announcements = relationship("Announcement", back_populates="creator")
