from contextlib import contextmanager
from sqlalchemy.orm import sessionmaker, Session
from app.infrastructure.db.engine import ENGINE

SessionLocal = sessionmaker(bind=ENGINE, autoflush=False, expire_on_commit=False)

@contextmanager
def uow() -> Session:
    session: Session = SessionLocal()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()
