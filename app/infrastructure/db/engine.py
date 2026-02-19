from sqlalchemy import create_engine
from app.config.settings import database_url

ENGINE = create_engine(database_url(), pool_pre_ping=True)
