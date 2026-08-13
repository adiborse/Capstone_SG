from pydantic import BaseModel


class MemberCreate(BaseModel):

    name: str
    email: str
    phone: str
    address: str