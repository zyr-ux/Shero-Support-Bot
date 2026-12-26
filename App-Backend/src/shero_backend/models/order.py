from sqlalchemy import CheckConstraint, ForeignKey, Integer, String, TypeDecorator
from sqlalchemy.orm import Mapped, mapped_column
from decimal import Decimal
# from shero_backend.repositories.database import Base
from shero_backend.models.base import Base

class Money(TypeDecorator):
    """Keep compatibility with the existing SQLite TEXT price columns."""
    impl = String(30)
    cache_ok = True

    def process_bind_param(self, value, dialect):
        return str(value) if value is not None else None

    def process_result_value(self, value, dialect):
        return Decimal(str(value)) if value is not None else None

class Order(Base):
    __tablename__ = "orders"
    __table_args__ = (CheckConstraint("quantity > 0"), CheckConstraint("CAST(unit_price AS NUMERIC) >= 0"), CheckConstraint("CAST(order_total AS NUMERIC) >= 0"))
    order_id: Mapped[str] = mapped_column(String(50), primary_key=True)
    customer_id: Mapped[str | None] = mapped_column(ForeignKey("users.id"), index=True)
    order_date: Mapped[str] = mapped_column(String(10))
    product_sku: Mapped[str] = mapped_column(String(100))
    product_name: Mapped[str] = mapped_column(String(255))
    quantity: Mapped[int] = mapped_column(Integer)
    unit_price: Mapped[Decimal] = mapped_column(Money())
    order_total: Mapped[Decimal] = mapped_column(Money())
    order_status: Mapped[str] = mapped_column(String(50))
    dispatched_date: Mapped[str | None] = mapped_column(String(10))
    estimated_delivery_date: Mapped[str | None] = mapped_column(String(10))
    delivered_date: Mapped[str | None] = mapped_column(String(10))
