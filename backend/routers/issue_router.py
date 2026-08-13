from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from database.database import get_db

from models.issue import Issue

from schemas.issue_schema import IssueCreate

router = APIRouter()


@router.get("/issues")
def get_issues(db: Session = Depends(get_db)):

    return db.query(Issue).all()


@router.post("/issues")
def issue_book(issue: IssueCreate,
               db: Session = Depends(get_db)):

    new_issue = Issue(**issue.model_dump())

    db.add(new_issue)

    db.commit()

    db.refresh(new_issue)

    return new_issue