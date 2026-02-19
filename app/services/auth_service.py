from dataclasses import dataclass
from sqlalchemy.orm import Session

from app.domain.models import User
from app.repositories.users_repo import UsersRepo
from app.security.password_hasher import PasswordHasher

@dataclass(frozen=True)
class AuthUser:
    id: int
    username: str
    is_admin: bool

class AuthService:
    def __init__(self, users: UsersRepo, hasher: PasswordHasher):
        self.users = users
        self.hasher = hasher

    def register(self, session: Session, username: str, password: str) -> None:
        username = username.strip()
        if len(username) < 3:
            raise ValueError("Username must be at least 3 characters.")
        if self.users.get_by_username(session, username):
            raise ValueError("Username already exists.")

        is_first = self.users.count(session) == 0
        rec = self.hasher.hash(password)

        self.users.add(session, User(
            username=username,
            password_hash=rec.hash_hex,
            password_salt=rec.salt_hex,
            is_admin=is_first
        ))

    def login(self, session: Session, username: str, password: str) -> AuthUser:
        username = username.strip()
        user = self.users.get_by_username(session, username)
        if not user:
            raise ValueError("Invalid username or password.")
        if not self.hasher.verify(password, user.password_salt, user.password_hash):
            raise ValueError("Invalid username or password.")
        return AuthUser(id=user.id, username=user.username, is_admin=user.is_admin)
