from app.domain.errors import OutOfStock

def ensure_can_add(stock: int, already_in_cart: int, add_qty: int) -> None:
    requested = already_in_cart + add_qty
    if requested > stock:
        raise OutOfStock(f"Not enough stock. In stock: {stock}. In cart: {already_in_cart}. Requested add: {add_qty}.")

def ensure_qty_within_stock(stock: int, qty: int) -> None:
    if qty > stock:
        raise OutOfStock(f"Not enough stock. In stock: {stock}. Requested: {qty}.")
