from sqlmodel import create_engine, Session
from sqlalchemy.orm import sessionmaker
from contextlib import contextmanager
from app.core.config import settings

engine = create_engine(
    settings.database_url,
    echo=settings.database_echo,
    pool_size=10,
    max_overflow=20,
    pool_pre_ping=True,
    pool_recycle=3600,
)

SessionLocal = sessionmaker(bind=engine, class_=Session, expire_on_commit=False)


def get_db_session():
    with SessionLocal() as session:
        yield session


@contextmanager
def get_db_context():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()
