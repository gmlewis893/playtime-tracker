from sqlalchemy import select

from playtime_tracker.models.playtime_delta import PlaytimeDelta
from playtime_tracker.database.models.playtime_delta import PlaytimeDeltaModel
from playtime_tracker.database.models.game import GameModel
from playtime_tracker.database.models.snapshot import SnapshotModel
from playtime_tracker.database.models.snapshot_game import SnapshotGameModel


class PlaytimeDeltaRepository:
    def __init__(self, session):
        self.session = session

    def create(self, delta: PlaytimeDelta) -> PlaytimeDelta:
        db_playtime_delta = PlaytimeDeltaModel(
            current_snapshot_game_id=delta.current_snapshot_game_id,
            previous_snapshot_game_id=delta.previous_snapshot_game_id,
            playtime_minutes=delta.playtime_minutes
        )

        self.session.add(db_playtime_delta)
        self.session.flush()

        return self._to_domain(db_playtime_delta)


    def get_by_id(self, id: int) -> PlaytimeDelta | None:
        retrieved_playtime_delta = self.session.scalar(
            select(PlaytimeDeltaModel)
            .where(PlaytimeDeltaModel.id == id)
        )

        if retrieved_playtime_delta is None:
            return None

        return self._to_domain(retrieved_playtime_delta)

    def get_latest_by_game(self, game_id: int) -> PlaytimeDelta | None:
        retrieved_playtime_delta = self.session.scalar(
            select(PlaytimeDeltaModel)
            .join(SnapshotGameModel, SnapshotGameModel.id == PlaytimeDeltaModel.current_snapshot_game_id)
            .join(SnapshotModel, SnapshotModel.id == SnapshotGameModel.snapshot_id)
            .where(SnapshotGameModel.game_id == game_id)
            .order_by(SnapshotModel.collected_at.desc())
            .limit(1)
        )

        if retrieved_playtime_delta is None:
            return None

        return self._to_domain(retrieved_playtime_delta)

    def get_all_by_game(self, game_id: int) -> list[PlaytimeDelta]:
        retrieved_playtime_deltas = self.session.scalars(
            select(PlaytimeDeltaModel)
            .join(SnapshotGameModel, SnapshotGameModel.id == PlaytimeDeltaModel.current_snapshot_game_id)
            .where(SnapshotGameModel.game_id == game_id)
        ).all()

        return [self._to_domain(i) for i in retrieved_playtime_deltas]

    def get_all_by_snapshot(self, snapshot_id: int) -> list[PlaytimeDelta]:
        retrieved_playtime_deltas = self.session.scalars(
            select(PlaytimeDeltaModel)
            .join(SnapshotGameModel, PlaytimeDeltaModel.current_snapshot_game_id == SnapshotGameModel.id)
            .where(SnapshotGameModel.snapshot_id == snapshot_id)
        ).all()

        return [self._to_domain(i) for i in retrieved_playtime_deltas]

    def _to_domain(self, db_playtime_delta: PlaytimeDeltaModel) -> PlaytimeDelta:
        return PlaytimeDelta(
            current_snapshot_game_id=db_playtime_delta.current_snapshot_game_id,
            previous_snapshot_game_id=db_playtime_delta.previous_snapshot_game_id,
            playtime_minutes=db_playtime_delta.playtime_minutes,
            id=db_playtime_delta.id
        )

