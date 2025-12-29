from sqlalchemy import Column, String, DateTime, Boolean, Text, Float, ForeignKey, Integer, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
import uuid

Base = declarative_base()

class Article(Base):
    __tablename__ = "articles"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    url = Column(Text, unique=True, nullable=False)
    title = Column(Text, nullable=False)
    content = Column(Text)
    source = Column(String(255))
    author = Column(String(255))
    published_date = Column(DateTime, nullable=False)
    scraped_date = Column(DateTime, server_default=func.now())
    content_type = Column(String(50)) # 'tech_news', 'finance', etc.
    decay_function = Column(String(50))
    last_updated = Column(DateTime)
    is_archived = Column(Boolean, default=False)

class Fact(Base):
    __tablename__ = "facts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    article_id = Column(UUID(as_uuid=True), ForeignKey("articles.id"))
    fact_text = Column(Text, nullable=False)
    entities = Column(JSON) # Named entities extracted by spaCy
    fact_type = Column(String(50))
    confidence_score = Column(Float)
    first_seen = Column(DateTime, server_default=func.now())
    last_verified = Column(DateTime)
    is_superseded = Column(Boolean, default=False)
    superseded_by = Column(UUID(as_uuid=True), ForeignKey("facts.id"), nullable=True)

class Query(Base):
    __tablename__ = "queries"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    query_text = Column(Text, nullable=False)
    query_count = Column(Integer, default=1)
    last_queried = Column(DateTime, server_default=func.now())
    avg_result_age_days = Column(Float)
    needs_refresh = Column(Boolean, default=False)

class Alert(Base):
    __tablename__ = "alerts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(String(255))
    query_text = Column(Text)
    alert_threshold_days = Column(Integer)
    last_result_date = Column(DateTime)
    is_triggered = Column(Boolean, default=False)
    created_at = Column(DateTime, server_default=func.now())
