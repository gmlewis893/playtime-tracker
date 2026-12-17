from sqlalchemy import select

from playtime_tracker.models.snapshot_game import SnapshotGame
from playtime_tracker.database.models.snapshot_game import SnapshotGameModel
from playtime_tracker.database.models.game import GameModel
from playtime_tracker.database.models.snapshot import SnapshotModel


class SnapshotGameRepository:
    def __init__(self, session):
        self.session = session

    def create(self, snapshot_game: SnapshotGame) -> SnapshotGame:
        snapshot = self.session.scalar(
            select(SnapshotModel).where(
                SnapshotModel.id == snapshot_game.snapshot_id
            )
        )

        if snapshot is None:
            raise ValueError(f"Unknown snapshot: {snapshot_game.snapshot_id}")

        game = self.session.scalar(
            select(GameModel).where(
                GameModel.id == snapshot_game.game_id
            )
        )

        if game is None:
            raise ValueError(f"Unknown game: {snapshot_game.game_id}")

        db_snapshot_game = self._to_db(snapshot_game)
        self.session.add(db_snapshot_game)
        self.session.flush()

        return self._to_domain(db_snapshot_game)

    def get_by_snapshot_and_game(self, snapshot_id: int, game_id: int) -> SnapshotGame | None:
        db_snapshot_game = self.session.execute(
            select(SnapshotGameModel).where(
                SnapshotGameModel.game_id == game_id,
                SnapshotGameModel.snapshot_id == snapshot_id
            )
        ).scalar_one_or_none()

        if db_snapshot_game is None:
            return None

        return self._to_domain(db_snapshot_game)


    def get_by_id(self, snapshot_game_id: int) -> SnapshotGame | None:
        db_game = self.session.get(SnapshotGameModel, snapshot_game_id)

        if db_game is None:
            return None

        return self._to_domain(db_game)

    def get_all_by_snapshot(self, snapshot_id: int) -> list[SnapshotGame]:
        db_snapshot_games = self.session.scalars(
            select(SnapshotGameModel)
            .join(SnapshotModel, SnapshotModel.id == SnapshotGameModel.snapshot_id)
            .where(SnapshotGameModel.snapshot_id == snapshot_id)
            .order_by(SnapshotModel.collected_at.desc())
        ).all()

        return [self._to_domain(db_model) for db_model in db_snapshot_games]

    def get_all_by_game(self, game_id: int) -> list[SnapshotGame]:
        db_snapshot_games = self.session.scalars(
            select(SnapshotGameModel).where(
                SnapshotGameModel.game_id == game_id
            )
        ).all()

        return [self._to_domain(db_model) for db_model in db_snapshot_games]

    def get_latest_by_game(self, game_id: int) -> SnapshotGame | None:
        db_snapshot_game = self.session.scalar(
            select(SnapshotGameModel)
                .join(SnapshotModel)
                .where(SnapshotGameModel.game_id == game_id)
                .order_by(
                    SnapshotModel.collected_at.desc(),
                    SnapshotGameModel.id.desc()
                ).limit(1)
        )

        if db_snapshot_game is None:
            return None

        return self._to_domain(db_snapshot_game)

    def _to_domain(self, db_snapshot_game: SnapshotGameModel) -> SnapshotGame:
        return SnapshotGame(
           snapshot_id=db_snapshot_game.snapshot_id,
           game_id=db_snapshot_game.game_id,
           playtime_minutes=db_snapshot_game.playtime_minutes,
           id=db_snapshot_game.id
        )

    def _to_db(self, snapshot_game: SnapshotGame) -> SnapshotGameModel:
        return SnapshotGameModel(
           snapshot_id=snapshot_game.snapshot_id,
           game_id=snapshot_game.game_id,
           playtime_minutes=snapshot_game.playtime_minutes,
           id=snapshot_game.id
        )

