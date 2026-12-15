from sqlalchemy import select

from playtime_tracker.models.playtime_delta import PlaytimeDelta
from playtime_tracker.database.models.playtime_delta import PlaytimeDeltaModel
from playtime_tracker.database.models.game import GameModel
from playtime_tracker.database.models.snapshot import SnapshotModel


class PlaytimeDeltaRepository:
    def __init__(self, session):
        self.session = session

    def create(self, delta: PlaytimeDelta) -> PlaytimeDelta:
        db_playtime_delta = PlaytimeDeltaModel(
            game_id=delta.game_id,
            snapshot_game_id=delta.snapshot_game_id,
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

    def get_by_game_and_snapshot(self, game_id: int, snapshot_id: int) -> PlaytimeDelta | None:
        retrieved_playtime_delta = self.session.scalar(
            select(PlaytimeDeltaModel)
            .where(
                PlaytimeDeltaModel.game_id == game_id,
                PlaytimeDeltaModel.snapshot_id == snapshot_id
            )
        )

        if retrieved_playtime_delta is None:
            return None

        return self._to_domain(retrieved_playtime_delta)

    def get_latest_by_game(self, game_id: int) -> PlaytimeDelta | None:
        retrieved_playtime_delta = self.session.scalar(
            select(PlaytimeDeltaModel)
            .join(SnapshotModel, PlaytimeDeltaModel.snapshot_id == SnapshotModel.id)
            .where(PlaytimeDeltaModel.game_id == game_id)
            .order_by(SnapshotModel.collected_at.desc())
            .limit(1)
        )

        if retrieved_playtime_delta is None:
            return None

        return self._to_domain(retrieved_playtime_delta)

    def get_all_by_game(self, game_id: int) -> list[PlaytimeDelta]:
        retrieved_playtime_deltas = self.session.scalars(
            select(PlaytimeDeltaModel)
            .where(PlaytimeDeltaModel.game_id == game_id)
        ).all()

        return [self._to_domain(i) for i in retrieved_playtime_deltas]

    def get_all_by_snapshot(self, snapshot_id: int) -> list[PlaytimeDelta]:
        retrieved_playtime_deltas = self.session.scalars(
            select(PlaytimeDeltaModel)
            .where(PlaytimeDeltaModel.snapshot_id == snapshot_id)
        ).all()

        return [self._to_domain(i) for i in retrieved_playtime_deltas]

    def _to_domain(self, db_playtime_delta: PlaytimeDeltaModel) -> PlaytimeDelta:
        return PlaytimeDelta(
            game_id=db_playtime_delta.game_id,
            snapshot_game_id=db_playtime_delta.snapshot_game_id,
            previous_snapshot_game_id=db_playtime_delta.previous_snapshot_game_id,
            playtime_minutes=db_playtime_delta.playtime_minutes,
            id=db_playtime_delta.id
        )

