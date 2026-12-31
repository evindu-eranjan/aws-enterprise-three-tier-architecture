from sqlalchemy import (
    Column,
    BigInteger,
    String,
    DateTime,
    Identity,
    text
)

from app.database import Base


class Employee(Base):
    __tablename__ = "employees"
    __table_args__ = {"schema": "hr"}

    id = Column(
        BigInteger,
        Identity(always=True),
        primary_key=True
    )

    name = Column(String(100), nullable=False)

    email = Column(
        String(255),
        unique=True,
        nullable=False
    )

    department = Column(String(100), nullable=False)

    position = Column(String(100), nullable=False)

    status = Column(
        String(20),
        nullable=False,
        server_default=text("'Active'")
    )

    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=text("CURRENT_TIMESTAMP")
    )
