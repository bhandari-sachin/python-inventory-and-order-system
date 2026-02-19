from sqlalchemy.orm import Session
from sqlalchemy import delete

from app.domain.models import Order, OrderItem, CartItem
from app.domain.policies.pricing import shipping_cost
from app.repositories.cart_repo import CartRepo
from app.repositories.products_repo import ProductsRepo
from app.repositories.orders_repo import OrdersRepo

class CheckoutService:
    def __init__(self, cart: CartRepo, products: ProductsRepo, orders: OrdersRepo):
        self.cart = cart
        self.products = products
        self.orders = orders

    def checkout(self, session: Session, user_id: int) -> Order:
        cart_items = self.cart.list_for_user(session, user_id)
        if not cart_items:
            raise ValueError("Cart is empty.")

        product_ids = [ci.product_id for ci in cart_items]
        locked_products = self.products.lock_for_update(session, product_ids)
        locked = {p.id: p for p in locked_products}

        subtotal = 0.0
        for ci in cart_items:
            p = locked.get(ci.product_id)
            if not p or not p.is_active:
                raise ValueError("A product in your cart is no longer available.")
            if ci.qty > p.stock:
                raise ValueError(f"Not enough stock for {p.product_code} ({p.name}). In stock: {p.stock}, needed: {ci.qty}.")
            subtotal += float(p.price) * ci.qty

        discount = 0.0
        shipping = shipping_cost(subtotal)
        total = max(0.0, subtotal - discount) + shipping

        order = Order(
            order_code=self.orders.next_order_code(session),
            user_id=user_id,
            subtotal=subtotal,
            shipping=shipping,
            discount=discount,
            total=total,
        )
        self.orders.add_order(session, order)
        session.flush()  # order.id available

        for ci in cart_items:
            p = locked[ci.product_id]
            p.stock -= ci.qty
            self.orders.add_item(session, OrderItem(
                order_id=order.id,
                product_id=p.id,
                qty=ci.qty,
                unit_price=float(p.price),
            ))

        session.execute(delete(CartItem).where(CartItem.user_id == user_id))
        return order
