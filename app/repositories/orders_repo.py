from sqlalchemy import select, func
from sqlalchemy.orm import Session
from app.domain.models import Order, OrderItem

class OrdersRepo:
    def next_order_code(self, session: Session) -> str:
        max_id = int(session.scalar(select(func.coalesce(func.max(Order.id), 0))))
        return f"O{max_id + 1:06d}"

    def add_order(self, session: Session, order: Order) -> None:
        session.add(order)

    def add_item(self, session: Session, item: OrderItem) -> None:
        session.add(item)

    def list_for_user(self, session: Session, user_id: int):
        return session.scalars(select(Order).where(Order.user_id == user_id).order_by(Order.created_at.desc())).all()
