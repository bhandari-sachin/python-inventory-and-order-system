from sqlalchemy import select, func
from sqlalchemy.orm import Session
from app.domain.models import Product

class ProductsRepo:
    def list_active(self, session: Session):
        return session.scalars(select(Product).where(Product.is_active == True).order_by(Product.id)).all()

    def search_active(self, session: Session, query: str):
        q = f"%{query.lower()}%"
        return session.scalars(
            select(Product).where(Product.is_active == True, func.lower(Product.name).like(q)).order_by(Product.id)
        ).all()

    def get_active_by_code(self, session: Session, code: str) -> Product | None:
        return session.scalar(select(Product).where(Product.product_code == code, Product.is_active == True))

    def get_by_code(self, session: Session, code: str) -> Product | None:
        return session.scalar(select(Product).where(Product.product_code == code))

    def next_product_code(self, session: Session) -> str:
        max_id = int(session.scalar(select(func.coalesce(func.max(Product.id), 0))))
        return f"P{1000 + max_id + 1}"

    def add(self, session: Session, product: Product) -> None:
        session.add(product)

    def lock_for_update(self, session: Session, product_ids: list[int]):
        return session.scalars(select(Product).where(Product.id.in_(product_ids)).with_for_update()).all()
