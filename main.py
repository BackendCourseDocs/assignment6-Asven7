"""
Book API with PostgreSQL database.
"""

import shutil
from datetime import datetime
from pathlib import Path
from typing import Optional

from fastapi import Depends, FastAPI, File, Form, HTTPException, Query, UploadFile
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from sqlalchemy import or_
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from models import BookModel

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Book API with PostgreSQL")

# Setup uploads
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)
app.mount("/images", StaticFiles(directory="uploads"), name="images")


# =============================================================================
# Pydantic Models (for API)
# =============================================================================

class Book(BaseModel):
    """Book Pydantic model for validation."""
    
    id: Optional[int] = None
    title: str = Field(..., min_length=3, max_length=100)
    author: str
    publisher: str
    image_url: Optional[str] = None
    created_at: Optional[str] = None
    
    class Config:
        from_attributes = True


# =============================================================================
# API Endpoints
# =============================================================================

@app.post("/books")
async def create_book(
    title: str = Form(..., min_length=3, max_length=100),
    author: str = Form(...),
    publisher: str = Form(...),
    image: UploadFile = File(...),
    db: Session = Depends(get_db)
) -> dict:
    """
    Create a new book with image upload.
    Saves to PostgreSQL database.
    """
    # Save image file
    file_ext = Path(image.filename).suffix
    filename = f"book_{datetime.now().timestamp()}{file_ext}"
    filepath = UPLOAD_DIR / filename
    
    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(image.file, buffer)
    
    # Create database record
    db_book = BookModel(
        title=title,
        author=author,
        publisher=publisher,
        image_path=f"/images/{filename}",
        created_at=datetime.now()
    )
    
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    
    return {
        "success": True,
        "data": {
            "id": db_book.id,
            "title": db_book.title,
            "author": db_book.author,
            "publisher": db_book.publisher,
            "image_url": db_book.image_path,
            "created_at": db_book.created_at.isoformat()
        }
    }


@app.get("/books/search")
def search_books(
    query: str = Query(..., min_length=3, max_length=100),
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
) -> dict:
    """
    Search books by title, author, or publisher with pagination.
    """
    q = f"%{query}%"
    
    # Search query
    books_query = db.query(BookModel).filter(
        or_(
            BookModel.title.ilike(q),
            BookModel.author.ilike(q),
            BookModel.publisher.ilike(q)
        )
    )
    
    # Get total count
    total = books_query.count()
    
    # Apply pagination
    books = books_query.offset((page - 1) * page_size).limit(page_size).all()
    
    return {
        "success": True,
        "data": {
            "books": [
                {
                    "id": b.id,
                    "title": b.title,
                    "author": b.author,
                    "publisher": b.publisher,
                    "image_url": b.image_path,
                    "created_at": b.created_at.isoformat()
                }
                for b in books
            ],
            "pagination": {
                "page": page,
                "page_size": page_size,
                "total": total,
                "total_pages": (total + page_size - 1) // page_size
            }
        }
    }
    
    
@app.get("/books")
def list_books(db: Session = Depends(get_db)) -> dict:
    """List all books."""
    books = db.query(BookModel).all()
    
    return {
        "success": True,
        "count": len(books),
        "data": [
            {
                "id": b.id,
                "title": b.title,
                "author": b.author,
                "publisher": b.publisher,
                "image_url": b.image_path,
                "created_at": b.created_at.isoformat()
            }
            for b in books
        ]
    }