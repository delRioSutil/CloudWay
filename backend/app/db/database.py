from sqlalchemy import URL, create_engine
from sqlalchemy.orm import sessionmaker

from app.core.config import settings

database_urL = URL.create(
    drivername="postgresql+psycopg",
    username=settings.postgres_user,
    password=settings.postgres_password.get_secret_value(),
    host=settings.postgres_host,
    port=5432,
    database=settings.postgres_db
)

engine = create_engine(database_urL, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False)