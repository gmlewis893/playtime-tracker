from datetime import datetime

from sqlalchemy import ForeignKey, String, func, DateTime, Integer, UniqueConstraint, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from playtime_tracker.database.base import Base


class PlaytimeDeltaModel(Base):
    __tablename__ = "playtime_deltas"

    __table_args__ = (
        UniqueConstraint(
            "current_snapshot_game_id",
            "previous_snapshot_game_id",
            name="uq_playtime_delta_snapshot_games"
        ),
        CheckConstraint(
            "playtime_minutes >= 0",
            name="ck_playtime_delta_non_negative"
        ),
        CheckConstraint(
            "previous_snapshot_game_id != current_snapshot_game_id",
            name="ck_playtime_delta_distinct_snapshot_games",
        )
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    current_snapshot_game_id: Mapped[int] = mapped_column(ForeignKey("snapshot_games.id"), nullable=False)
    previous_snapshot_game_id: Mapped[int] = mapped_column(ForeignKey("snapshot_games.id"), nullable=False)
    playtime_minutes: Mapped[int] = mapped_column(Integer, nullable=False)

    previous_snapshot_game: Mapped["SnapshotGameModel"] = relationship(foreign_keys=[previous_snapshot_game_id])
    current_snapshot_game: Mapped["SnapshotGameModel"] = relationship(foreign_keys=[current_snapshot_game_id])

