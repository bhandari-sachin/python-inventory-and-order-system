from app.ui.console.dispatcher import run_menu
from app.ui.console.prompts import prompt_str, prompt_int, pause
from app.ui.console.renderer import show_products, show_cart, money
from app.ui.console.context import AppContext

def store_menu(ctx: AppContext) -> None:
    if not ctx.current_user:
        return

    def browse() -> bool:
        try:
            with ctx.uow() as session:
                products = ctx.catalog.list_products(session)
            show_products(products)
        except Exception as e:
            print(f"Error: {e}")
        pause()
        return False

    def search() -> bool:
        q = prompt_str("Search query: ")
        try:
            with ctx.uow() as session:
                products = ctx.catalog.search(session, q)
            show_products(products)
        except Exception as e:
            print(f"Error: {e}")
        pause()
        return False

    def view_cart() -> bool:
        try:
            with ctx.uow() as session:
                items = ctx.cart.view_cart(session, ctx.current_user.id)
                for ci in items:
                    _ = ci.product.name
            show_cart(items)
        except Exception as e:
            print(f"Error: {e}")
        pause()
        return False

    def add_to_cart() -> bool:
        code = prompt_str("Product code: ")
        qty = prompt_int("Quantity: ")
        try:
            with ctx.uow() as session:
                ctx.cart.add_to_cart(session, ctx.current_user.id, code, qty)
            print("Added to cart.")
        except Exception as e:
            print(f"Error: {e}")
        pause()
        return False

    def set_qty() -> bool:
        code = prompt_str("Product code: ")
        qty = prompt_int("New quantity (0 removes): ")
        try:
            with ctx.uow() as session:
                ctx.cart.set_qty(session, ctx.current_user.id, code, qty)
            print("Cart updated.")
        except Exception as e:
            print(f"Error: {e}")
        pause()
        return False

    def checkout() -> bool:
        try:
            with ctx.uow() as session:
                order = ctx.checkout.checkout(session, ctx.current_user.id)
            print("\nCheckout successful!")
            print(f"Order:   {order.order_code}")
            print(f"Subtotal:{money(order.subtotal)}")
            print(f"Shipping:{money(order.shipping)}")
            print(f"Discount:{money(order.discount)}")
            print(f"TOTAL:   {money(order.total)}")
        except Exception as e:
            print(f"Checkout failed: {e}")
        pause()
        return False

    def admin_menu() -> bool:
        if not ctx.current_user.is_admin:
            print("Access denied.")
            pause()
            return False
        from app.ui.console.menus.admin_menu import admin_menu
        admin_menu(ctx)
        return False

    def logout() -> bool:
        ctx.current_user = None
        print("Logged out.")
        pause()
        return True

    actions = {
        "1": ("Browse products", browse),
        "2": ("Search products", search),
        "3": ("View cart", view_cart),
        "4": ("Add to cart", add_to_cart),
        "5": ("Update cart item quantity", set_qty),
        "6": ("Checkout", checkout),
        "0": ("Logout", logout),
    }
    if ctx.current_user.is_admin:
        actions["9"] = ("Admin menu", admin_menu)

    run_menu("STORE MENU", actions)
