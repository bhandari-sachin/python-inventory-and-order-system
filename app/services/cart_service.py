from sqlalchemy.orm import Session
from app.domain.models import CartItem
from app.domain.policies.stock import ensure_can_add, ensure_qty_within_stock
from app.repositories.cart_repo import CartRepo
from app.repositories.products_repo import ProductsRepo

class CartService:
    def __init__(self, cart: CartRepo, products: ProductsRepo):
        self.cart = cart
        self.products = products

    def view_cart(self, session: Session, user_id: int):
        return self.cart.list_for_user(session, user_id)

    def add_to_cart(self, session: Session, user_id: int, product_code: str, qty: int) -> None:
        if qty <= 0:
            raise ValueError("Quantity must be > 0.")

        p = self.products.get_active_by_code(session, product_code.strip())
        if not p:
            raise ValueError("Product not found (or inactive).")

        item = self.cart.get_item(session, user_id, p.id)
        already = item.qty if item else 0

        ensure_can_add(stock=p.stock, already_in_cart=already, add_qty=qty)

        if item:
            item.qty = already + qty
        else:
            self.cart.add(session, CartItem(user_id=user_id, product_id=p.id, qty=qty))

    def set_qty(self, session: Session, user_id: int, product_code: str, new_qty: int) -> None:
        if new_qty < 0:
            raise ValueError("Quantity cannot be negative.")

        p = self.products.get_active_by_code(session, product_code.strip())
        if not p:
            raise ValueError("Product not found (or inactive).")

        ensure_qty_within_stock(stock=p.stock, qty=new_qty)

        item = self.cart.get_item(session, user_id, p.id)
        if new_qty == 0:
            if item:
                session.delete(item)
            return

        if item:
            item.qty = new_qty
        else:
            self.cart.add(session, CartItem(user_id=user_id, product_id=p.id, qty=new_qty))

    def clear(self, session: Session, user_id: int) -> None:
        self.cart.clear(session, user_id)
