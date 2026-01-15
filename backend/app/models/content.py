import uuid
from sqlalchemy import Column, String, Integer, Text, Boolean, DateTime, func, ForeignKey, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from ..database import Base

# Programming Languages
class ProgrammingLanguage(Base):
    __tablename__ = "programming_languages"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(100), nullable=False)
    slug = Column(String(100), unique=True, nullable=False, index=True)
    description = Column(Text, nullable=True)
    icon_url = Column(Text, nullable=True)
    difficulty_level = Column(String(20), nullable=True) # beginner, intermediate, advanced
    is_active = Column(Boolean, default=True)
    order_index = Column(Integer, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    sections = relationship("LanguageSection", back_populates="language", cascade="all, delete")

class LanguageSection(Base):
    __tablename__ = "language_sections"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    language_id = Column(UUID(as_uuid=True), ForeignKey("programming_languages.id", ondelete="CASCADE"))
    title = Column(String(255), nullable=False)
    slug = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    order_index = Column(Integer, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    language = relationship("ProgrammingLanguage", back_populates="sections")
    content = relationship("SectionContent", back_populates="section", cascade="all, delete")

class SectionContent(Base):
    __tablename__ = "section_content"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    section_id = Column(UUID(as_uuid=True), ForeignKey("language_sections.id", ondelete="CASCADE"), index=True)
    content_type = Column(String(50), default='text') # text, code, image
    content = Column(Text, nullable=False)
    code_language = Column(String(50), nullable=True)
    order_index = Column(Integer, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    section = relationship("LanguageSection", back_populates="content")

# Frameworks
class Framework(Base):
    __tablename__ = "frameworks"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(100), nullable=False)
    slug = Column(String(100), unique=True, nullable=False)
    description = Column(Text, nullable=True)
    icon_url = Column(Text, nullable=True)
    category = Column(String(50), nullable=True) # frontend, backend, fullstack
    difficulty_level = Column(String(20), nullable=True)
    is_active = Column(Boolean, default=True)
    order_index = Column(Integer, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    sections = relationship("FrameworkSection", back_populates="framework", cascade="all, delete")

class FrameworkSection(Base):
    __tablename__ = "framework_sections"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    framework_id = Column(UUID(as_uuid=True), ForeignKey("frameworks.id", ondelete="CASCADE"))
    title = Column(String(255), nullable=False)
    slug = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    order_index = Column(Integer, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    framework = relationship("Framework", back_populates="sections")
    content = relationship("FrameworkContent", back_populates="section", cascade="all, delete")

class FrameworkContent(Base):
    __tablename__ = "framework_content"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    section_id = Column(UUID(as_uuid=True), ForeignKey("framework_sections.id", ondelete="CASCADE"), index=True)
    content_type = Column(String(50), default='text')
    content = Column(Text, nullable=False)
    code_language = Column(String(50), nullable=True)
    order_index = Column(Integer, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    section = relationship("FrameworkSection", back_populates="content")

# User Progress
class UserProgress(Base):
    __tablename__ = "user_progress"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), index=True)
    content_type = Column(String(50), nullable=True) # language, framework, course
    content_id = Column(UUID(as_uuid=True), nullable=True)
    progress_percentage = Column(Integer, default=0)
    completed = Column(Boolean, default=False)
    last_accessed = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", back_populates="progress")
    __table_args__ = (UniqueConstraint('user_id', 'content_type', 'content_id', name='_user_content_uc'),)
