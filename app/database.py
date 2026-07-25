from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

SQLALCHEMY_DATABASE_URI = 'sqlite:///./todo.db'

engine = create_engine(
    SQLALCHEMY_DATABASE_URI, 
    connect_args={"check_same_thread": False}
)

Sessionlocal = sessionmaker(autoflush=False, blind=engine)

class Base(DeclarativeBase):
    ...

def get_db():
    db = Sessionlocal()
    try:
        yield db
    finally:
        db.close()