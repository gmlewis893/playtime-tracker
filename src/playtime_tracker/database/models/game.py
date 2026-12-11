from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from playtime_tracker.database.base import Base

class GameModel(Base):
    __tablename__ = "games"

    __table_args__ = (
        UniqueConstraint(
            "source_id",
            "external_id",
            name="uq_game_source_external_id"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    source_id: Mapped[int] = mapped_column(ForeignKey("sources.id"), nullable=False)
    external_id: Mapped[str] = mapped_column(String(100), nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    source: Mapped["SourceModel"] = relationship(back_populates="games")
    snapshot_game: Mapped["SnapshotGameModel"] = relationship(back_populates="game")

