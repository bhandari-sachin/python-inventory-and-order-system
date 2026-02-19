from sqlalchemy.orm import Session
from app.repositories.products_repo import ProductsRepo

class CatalogService:
    def __init__(self, products: ProductsRepo):
        self.products = products

    def list_products(self, session: Session):
        return self.products.list_active(session)

    def search(self, session: Session, query: str):
        return self.products.search_active(session, query.strip())
