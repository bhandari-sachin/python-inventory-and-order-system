from sqlalchemy.orm import Session
from app.domain.errors import AccessDenied
from app.domain.models import Product
from app.repositories.products_repo import ProductsRepo

class AdminService:
    def __init__(self, products: ProductsRepo):
        self.products = products

    def _require_admin(self, is_admin: bool):
        if not is_admin:
            raise AccessDenied("Admin only.")

    def add_product(self, session: Session, is_admin: bool, name: str, price: float, stock: int) -> Product:
        self._require_admin(is_admin)
        name = name.strip()
        if not name:
            raise ValueError("Name cannot be empty.")
        if price < 0 or stock < 0:
            raise ValueError("Price/Stock must be non-negative.")

        code = self.products.next_product_code(session)
        p = Product(product_code=code, name=name, price=price, stock=stock, is_active=True)
        self.products.add(session, p)
        return p

    def update_product(self, session: Session, is_admin: bool, code: str, name, price, stock) -> bool:
        self._require_admin(is_admin)
        p = self.products.get_by_code(session, code.strip())
        if not p:
            return False
        if name is not None and name.strip() != "":
            p.name = name.strip()
        if price is not None:
            if price < 0: raise ValueError("Price cannot be negative.")
            p.price = price
        if stock is not None:
            if stock < 0: raise ValueError("Stock cannot be negative.")
            p.stock = stock
        return True

    def deactivate(self, session: Session, is_admin: bool, code: str) -> bool:
        self._require_admin(is_admin)
        p = self.products.get_by_code(session, code.strip())
        if not p:
            return False
        p.is_active = False
        return True
