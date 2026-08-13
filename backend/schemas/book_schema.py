from pydantic import BaseModel


class BookCreate(BaseModel):

    title: str
    author: str
    isbn: str
    category: str
    publication_year: int
    quantity: int
    available_quantity: int