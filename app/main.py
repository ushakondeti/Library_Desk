from fastapi import FastAPI

from contextlib import asynccontextmanager
from app import models
from app.database import Base, engine
from app.routers import auth, books

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    yield

app = FastAPI(title="LibraryDesk", version="1.0.0", lifespan=lifespan)

app.include_router(books.router)
app.include_router(auth.router)

@app.get("/health")
def health():
    return{"status": "ok"}






              