from sqlalchemy import select

from playtime_tracker.models.playtime_delta import PlaytimeDelta
from playtime_tracker.database.models.playtime_delta import PlaytimeDeltaModel
from playtime_tracker.database.models.game import GameModel
from playtime_tracker.database.models.snapshot import SnapshotModel


class PlaytimeDeltaRepository:
    def __init__(self, session):
        self.session = session

    def _to_domain(self, db_playtime_delta: PlaytimeDeltaModel) -> PlaytimeDelta:
        return PlaytimeDelta(
            game_id=db_playtime_delta.game_id,
                snapshot_id=db_playtime_delta.snapshot_id,
                previous_snapshot_id=db_playtime_delta.previous_snapshot_id,
                playtime_minutes=db_playtime_delta.playtime_minutes,
                id=db_playtime_delta.id
            )

