from sqlalchemy import Column
from sqlalchemy import Date
from sqlalchemy import ForeignKey
from sqlalchemy import Integer
from sqlalchemy import String

from database.database import Base


class Issue(Base):

    __tablename__ = "issues"

    id = Column(Integer, primary_key=True, index=True)

    book_id = Column(Integer, ForeignKey("books.id"))

    member_id = Column(Integer, ForeignKey("members.id"))

    issue_date = Column(Date)

    return_date = Column(Date)

    status = Column(String(20))