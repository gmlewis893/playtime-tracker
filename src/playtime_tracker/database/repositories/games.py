from sqlalchemy import select
from sqlalchemy.orm import Session

from playtime_tracker.models.game import Game
from playtime_tracker.database.models.games import GameModel
from playtime_tracker.database.models.source import SourceModel


class GameRepository:

    def __init__(self, session: Session):
        self.session = session

    def create(self, game: Game) -> Game:
        source = self.session.scalar(
            select(SourceModel).where(
                SourceModel.code == game.source
            )
        )

        if source is None:
            raise ValueError(f"Unknown source: {game.source}")

        db_game = GameModel(
            source_id=source.id,
            external_id=game.external_id,
            name=game.name
        )

        self.session.add(db_game)
        self.session.flush()

        return self._to_domain(db_game)

    def update(self, game: Game) -> Game:
        db_game = self.session.get(GameModel, game.id)

        if db_game is None:
            raise ValueError(f"Game not found: {game.id}")

        source = self.session.scalar(
            select(SourceModel).where(
                SourceModel.code == game.source
            )
        )

        db_game.source_id = source.id
        db_game.external_id = game.external_id
        db_game.name = game.name

        self.session.flush()

        return self._to_domain(db_game)

    def get_or_create(self, game: Game) -> Game:
        existing_game = self.get_by_external_id(
            source_id=game.source,
            external_id=game.external_id
        )

        if existing_game is None:
            return self.create(game)

        return self.update(
            Game(
                id=existing_game.id,
                source=game.source,
                external_id=game.external_id,
                name=game.name
            )
        )

    def get_by_id(self, game_id: int) -> Game | None:
        db_game = self.session.get(GameModel, game_id)

        if db_game is None:
            return None

        return self._to_domain(db_game)

    def get_by_external_id(self, source_id: str, external_id: str) -> Game | None:
        statement = (
            select(GameModel)
            .join(GameModel.source)
            .where(
                SourceModel.code == source_id,
                GameModel.external_id == external_id
            )
        )

        db_game = self.session.scalar(statement)

        if db_game is None:
            return None

        return self._to_domain(db_game)

    def _to_domain(self, db_game: GameModel) -> Game:
        return Game(
            id=db_game.id,
            source=db_game.source.code,
            external_id=db_game.external_id,
            name=db_game.name
        )
