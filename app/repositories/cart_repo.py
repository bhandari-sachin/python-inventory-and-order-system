from sqlalchemy import select, delete
from sqlalchemy.orm import Session
from app.domain.models import CartItem

class CartRepo:
    def list_for_user(self, session: Session, user_id: int):
        return session.scalars(select(CartItem).where(CartItem.user_id == user_id).order_by(CartItem.product_id)).all()

    def get_item(self, session: Session, user_id: int, product_id: int) -> CartItem | None:
        return session.scalar(select(CartItem).where(CartItem.user_id == user_id, CartItem.product_id == product_id))

    def add(self, session: Session, item: CartItem) -> None:
        session.add(item)

    def clear(self, session: Session, user_id: int) -> None:
        session.execute(delete(CartItem).where(CartItem.user_id == user_id))
