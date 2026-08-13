from datetime import date
from pydantic import BaseModel


class IssueCreate(BaseModel):

    book_id: int
    member_id: int
    issue_date: date
    return_date: date
    status: str