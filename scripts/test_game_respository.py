from playtime_tracker.models.game import Game
from playtime_tracker.database.connection import SessionLocal
from playtime_tracker.database.models.source import SourceModel
from playtime_tracker.database.repositories.games import GameRepository

with SessionLocal.begin() as session:
    source = SourceModel(code="steam", name="Steam")
    session.add(source)

with SessionLocal.begin() as session:
    repository = GameRepository(session)

    game = Game(
        source="steam",
        external_id="730",
        name="Counter-Strike 2"
    )

    saved_game = repository.create(game)

    print(saved_game)
