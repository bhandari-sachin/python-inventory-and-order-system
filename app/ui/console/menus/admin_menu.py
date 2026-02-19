from app.ui.console.dispatcher import run_menu
from app.ui.console.prompts import prompt_str, prompt_int, prompt_float, pause
from app.ui.console.context import AppContext

def admin_menu(ctx: AppContext) -> None:
    def add_product() -> bool:
        name = prompt_str("Name: ")
        price = prompt_float("Price: ")
        stock = prompt_int("Stock: ")
        try:
            with ctx.uow() as session:
                p = ctx.admin.add_product(session, True, name, price, stock)
            print(f"Added {p.product_code} ({p.name})")
        except Exception as e:
            print(f"Error: {e}")
        pause()
        return False

    def update_product() -> bool:
        code = prompt_str("Product code: ")
        name = prompt_str("New name (blank=skip): ")
        price_s = prompt_str("New price (blank=skip): ")
        stock_s = prompt_str("New stock (blank=skip): ")

        name_val = name if name != "" else None
        price_val = float(price_s) if price_s != "" else None
        stock_val = int(stock_s) if stock_s != "" else None

        try:
            with ctx.uow() as session:
                ok = ctx.admin.update_product(session, True, code, name_val, price_val, stock_val)
            print("Updated." if ok else "Product not found.")
        except Exception as e:
            print(f"Error: {e}")
        pause()
        return False

    def deactivate() -> bool:
        code = prompt_str("Product code: ")
        try:
            with ctx.uow() as session:
                ok = ctx.admin.deactivate(session, True, code)
            print("Deactivated." if ok else "Product not found.")
        except Exception as e:
            print(f"Error: {e}")
        pause()
        return False

    run_menu("ADMIN MENU", {
        "1": ("Add product", add_product),
        "2": ("Update product", update_product),
        "3": ("Deactivate product", deactivate),
        "0": ("Back", lambda: True),
    })
