from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database.database import Base
from database.database import engine

from routers.book_router import router as book_router
from routers.member_router import router as member_router
from routers.issue_router import router as issue_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

Base.metadata.create_all(bind=engine)

app.include_router(book_router)
app.include_router(member_router)
app.include_router(issue_router)