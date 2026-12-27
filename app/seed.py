from sqlalchemy import select
from app.config import settings
from app.database import Base, SessionLocal,engine
from app.models import Book,User
from app.security import hash_password

Books = [
    ("Atomic Habits", "James Clear", "9780735211292", 3),
    ("The Programatic Programmer", "Andrew Hunt", "9780201616224", 2),
    ("Clean Code", "Robert C. Martin", "9780132350884", 1),
    ("Python Crash Course", "Eric Matthes", "9781593279288", 4),
    ("Deep Work", "Cal Newport", "9781455586691", 2),
    ("Think like a Programmer", "V. Anton Spraul", "9781593274245", 1),
]

def run() -> None:
    Base.metadata.create_all(engine)
    with SessionLocal() as db:
        if not db.scalar(select(User).where(User.email == settings.librarian_email)):
            db.add(User(name="Head librarian",
                        email=settings.librarian_email,
                        hashed_password=hash_password(settings.librarian_password),
                        role="librarian"))
        
       
        for title, author, isbn, copies in Books:
            if not db.scalar(select(Book).where(Book.isbn == isbn)):
               db.add(Book(title=title, author=author, isbn=isbn,
                            copies_total=copies, copies_available=copies))
        db.commit()
    print("seed done successfully:", len(Books), "books added")

if __name__ == "__main__":
    run()