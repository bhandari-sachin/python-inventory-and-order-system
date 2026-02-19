from app.infrastructure.db.engine import ENGINE
from app.infrastructure.db.base import Base
from app.infrastructure.db.session import uow

from app.repositories.users_repo import UsersRepo
from app.repositories.products_repo import ProductsRepo
from app.repositories.cart_repo import CartRepo
from app.repositories.orders_repo import OrdersRepo

from app.security.password_hasher import PasswordHasher

from app.services.auth_service import AuthService
from app.services.catalog_service import CatalogService
from app.services.cart_service import CartService
from app.services.checkout_service import CheckoutService
from app.services.admin_service import AdminService

from app.ui.console.context import AppContext
from app.ui.console.menus.welcome_menu import welcome_menu


def run_app() -> None:
    # Create tables on first run
    Base.metadata.create_all(bind=ENGINE)

    # Wire dependencies
    users_repo = UsersRepo()
    products_repo = ProductsRepo()
    cart_repo = CartRepo()
    orders_repo = OrdersRepo()
    hasher = PasswordHasher()

    auth_service = AuthService(users_repo, hasher)
    catalog_service = CatalogService(products_repo)
    cart_service = CartService(cart_repo, products_repo)
    checkout_service = CheckoutService(cart_repo, products_repo, orders_repo)
    admin_service = AdminService(products_repo)

    ctx = AppContext(
        uow=uow,
        auth=auth_service,
        catalog=catalog_service,
        cart=cart_service,
        checkout=checkout_service,
        admin=admin_service,
    )

    # Start UI
    welcome_menu(ctx)
