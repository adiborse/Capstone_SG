from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from database.database import get_db

from models.book import Book

from schemas.book_schema import BookCreate

router = APIRouter()


@router.get("/books")
def get_books(db: Session = Depends(get_db)):

    return db.query(Book).all()


@router.post("/books")
def add_book(book: BookCreate,
             db: Session = Depends(get_db)):

    new_book = Book(**book.model_dump())

    db.add(new_book)

    db.commit()

    db.refresh(new_book)

    return new_book


@router.delete("/books/{book_id}")
def delete_book(book_id: int,
                db: Session = Depends(get_db)):

    book = db.query(Book).filter(Book.id == book_id).first()

    db.delete(book)

    db.commit()

    return {"message": "Book deleted"}