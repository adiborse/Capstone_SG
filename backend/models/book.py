from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from database.database import Base


class Book(Base):

    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String(100))

    author = Column(String(100))

    isbn = Column(String(50))

    category = Column(String(100))

    publication_year = Column(Integer)

    quantity = Column(Integer)

    available_quantity = Column(Integer)