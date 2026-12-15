from datetime import datetime

from sqlalchemy import ForeignKey, String, func, DateTime, Integer, UniqueConstraint, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from playtime_tracker.database.base import Base


class PlaytimeDeltaModel(Base):
    __tablename__ = "playtime_deltas"

    __table_args__ = (
        UniqueConstraint(
            "snapshot_id",
            "game_id",
            name="uq_deltas_snapshot_game_id"
        ),
        CheckConstraint(
            "playtime_minutes >= 0",
            name="ck_playtime_delta_non_negative"
        )
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    game_id: Mapped[int] = mapped_column(ForeignKey("games.id"), nullable=False)
    snapshot_game_id: Mapped[int] = mapped_column(ForeignKey("snapshot_games.id"), nullable=False)
    previous_snapshot_game_id: Mapped[int] = mapped_column(ForeignKey("snapshot_games.id"), nullable=False)
    playtime_minutes: Mapped[int] = mapped_column(Integer, nullable=False)

    game: Mapped["GameModel"] = relationship()
    previous_snapshot_game: Mapped["SnapshotGameModel"] = relationship(foreign_keys=[previous_snapshot_game_id])
    current_snapshot_game: Mapped["SnapshotGameModel"] = relationship(foreign_keys=[snapshot_game_id])

