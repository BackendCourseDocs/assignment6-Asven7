"""
SQLAlchemy database models.
"""

from sqlalchemy import Column, DateTime, Integer, String

from database import Base


class BookModel(Base):
    """Book table in database."""
    
    __tablename__ = "books"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    author = Column(String(100), nullable=False)
    publisher = Column(String(100), nullable=False)
    image_path = Column(String(255), nullable=True)
    created_at = Column(DateTime, nullable=False)