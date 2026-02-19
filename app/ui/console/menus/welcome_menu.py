from app.ui.console.dispatcher import run_menu
from app.ui.console.prompts import prompt_str, pause
from app.ui.console.context import AppContext

def welcome_menu(ctx: AppContext) -> None:
    def do_register() -> bool:
        username = prompt_str("Username: ")
        password = prompt_str("Password (min 6): ")
        try:
            with ctx.uow() as session:
                ctx.auth.register(session, username, password)
            print("Registered. (First user becomes admin.)")
        except Exception as e:
            print(f"Error: {e}")
        pause()
        return False

    def do_login() -> bool:
        username = prompt_str("Username: ")
        password = prompt_str("Password: ")
        try:
            with ctx.uow() as session:
                ctx.current_user = ctx.auth.login(session, username, password)
            print(f"Welcome, {ctx.current_user.username}! Admin={ctx.current_user.is_admin}")
            pause()
            from app.ui.console.menus.store_menu import store_menu
            store_menu(ctx)
        except Exception as e:
            print(f"Error: {e}")
            ctx.current_user = None
            pause()
        return False

    run_menu("MINI AMAZON", {
        "1": ("Register", do_register),
        "2": ("Login", do_login),
        "0": ("Exit", lambda: True),
    })
