from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker, declarative_base

from app.config import get_database_secret
from app.config import DB_SSL_ROOT_CERT


secret = get_database_secret()

DATABASE_URL = URL.create(
    drivername="postgresql+psycopg2",
    username=secret["username"],
    password=secret["password"],
    host=secret["host"],
    port=int(secret.get("port", 5432)),
    database=secret["dbname"]
)

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_size=5,
    max_overflow=5,
    pool_recycle=1800,
    connect_args={
        "sslmode": "verify-full",
        "sslrootcert": DB_SSL_ROOT_CERT,
        "connect_timeout": 5
    }
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
