from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from database.database import Base


class Member(Base):

    __tablename__ = "members"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100))

    email = Column(String(100))

    phone = Column(String(20))

    address = Column(String(200))