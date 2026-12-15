from datetime import datetime

from sqlalchemy import DateTime, JSON, func, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from playtime_tracker.database.base import Base


class RawCollectionModel(Base):
    __tablename__ = "raw_collections"

    id: Mapped[int] = mapped_column(primary_key=True)
    source_id: Mapped[int] = mapped_column(ForeignKey("sources.id"), nullable=False)
    payload: Mapped[dict] = mapped_column(JSON, nullable=False)
