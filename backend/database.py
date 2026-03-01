import os

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Allow overriding the DB URL from the environment (used by docker-compose)
DATABASE_URL = os.getenv(
    "DB_URL",
    "postgresql://postgres:postgres@db/cloudnetmonitor",
)

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()