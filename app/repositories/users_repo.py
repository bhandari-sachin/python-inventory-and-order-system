from sqlalchemy import select, func
from sqlalchemy.orm import Session
from app.domain.models import User

class UsersRepo:
    def count(self, session: Session) -> int:
        return int(session.scalar(select(func.count()).select_from(User)))

    def get_by_username(self, session: Session, username: str) -> User | None:
        return session.scalar(select(User).where(User.username == username))

    def add(self, session: Session, user: User) -> None:
        session.add(user)
