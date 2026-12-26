from datetime import UTC, datetime
from sqlalchemy import DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column
# from shero_backend.repositories.database import Base
from shero_backend.config.ids import new_ticket_id
from shero_backend.models.base import Base

class Ticket(Base):
    __tablename__ = "tickets"
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=new_ticket_id)
    customer_id: Mapped[str] = mapped_column(ForeignKey("users.id"), index=True)
    conversation_id: Mapped[str] = mapped_column(ForeignKey("conversations.id"))
    order_id: Mapped[str | None] = mapped_column(ForeignKey("orders.order_id"))
    assigned_reviewer_id: Mapped[str | None] = mapped_column(ForeignKey("users.id"))
    summary: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(30), default="queued", index=True)
    decision: Mapped[str | None] = mapped_column(String(30))
    public_reply: Mapped[str | None] = mapped_column(Text)
    reply_published_at: Mapped[datetime | None] = mapped_column(DateTime)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(UTC).replace(tzinfo=None))
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(UTC).replace(tzinfo=None), onupdate=lambda: datetime.now(UTC).replace(tzinfo=None))
    resolved_at: Mapped[datetime | None] = mapped_column(DateTime)

