from dataclasses import dataclass
from typing import Callable, Optional

from sqlalchemy.orm import Session
from app.services.auth_service import AuthService, AuthUser
from app.services.catalog_service import CatalogService
from app.services.cart_service import CartService
from app.services.checkout_service import CheckoutService
from app.services.admin_service import AdminService

@dataclass
class AppContext:
    uow: Callable[[], Session]
    auth: AuthService
    catalog: CatalogService
    cart: CartService
    checkout: CheckoutService
    admin: AdminService
    current_user: Optional[AuthUser] = None
