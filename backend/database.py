import os

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Allow overriding the DB URL from the environment (used by docker-compose)
DATABASE_URL = os.getenv(
    "DB_URL",
    "postgresql://postgres:postgres@db/cloudnetmonitor",
)

# special handling when running with in-memory sqlite: we need a single shared connection
# otherwise each new connection gets a fresh empty database and tables disappear.
if DATABASE_URL.startswith("sqlite://") and ":memory:" in DATABASE_URL:
    from sqlalchemy.pool import StaticPool

    engine = create_engine(
        DATABASE_URL,
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
else:
    engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()