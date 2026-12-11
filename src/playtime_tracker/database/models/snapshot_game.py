from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, UniqueConstraint, func, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from playtime_tracker.database.base import Base

class SnapshotGameModel(Base):
    __tablename__ = "snapshot_games"

    __table_args__ = (
        UniqueConstraint(
            "snapshot_id",
            "game_id",
            name="uq_snapshotgame_snapshot_game_id"
        ),
    )
    id: Mapped[int] = mapped_column(primary_key=True)
    snapshot_id: Mapped[int] = mapped_column(
        ForeignKey("snapshots.id"),
        nullable=False
    )
    game_id: Mapped[int] = mapped_column(
        ForeignKey("games.id"),
        nullable=False
    )
    playtime_minutes: Mapped[int] = mapped_column(nullable=False)

    snapshot: Mapped["SnapshotModel"] = relationship(back_populates="snapshot_games")
    game: Mapped["GameModel"] = relationship(back_populates="snapshot_game")

