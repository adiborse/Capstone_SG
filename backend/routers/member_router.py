from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from database.database import get_db

from models.member import Member

from schemas.member_schema import MemberCreate

router = APIRouter()


@router.get("/members")
def get_members(db: Session = Depends(get_db)):

    return db.query(Member).all()


@router.post("/members")
def add_member(member: MemberCreate,
               db: Session = Depends(get_db)):

    new_member = Member(**member.model_dump())

    db.add(new_member)

    db.commit()

    db.refresh(new_member)

    return new_member