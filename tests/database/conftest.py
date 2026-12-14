import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from playtime_tracker.database.base import Base
from playtime_tracker.models.game import Game
from playtime_tracker.models.source import Source
from playtime_tracker.models.snapshot import Snapshot, SnapshotStatus
from playtime_tracker.models.snapshot_game import SnapshotGame
from playtime_tracker.database.models import GameModel, SourceModel, SnapshotModel, SnapshotGameModel
from playtime_tracker.database.repositories.game import GameRepository
from playtime_tracker.database.repositories.source import SourceRepository
from playtime_tracker.database.repositories.snapshot import SnapshotRepository
from playtime_tracker.database.repositories.snapshot_game import SnapshotGameRepository


@pytest.fixture
def session():
    engine = create_engine("sqlite:///:memory:")

    Base.metadata.create_all(engine)

    with Session(engine) as session:
        yield session

    engine.dispose()

@pytest.fixture
def source(session) -> Source:
    source = Source(name="Steam", code="steam")

    source_repository = SourceRepository(session)

    return source_repository.create(source)

@pytest.fixture
def game(session, source) -> Game:
    game = Game(source.code, external_id="730", name="Counter Strike")

    game_repository = GameRepository(session)

    return game_repository.create(game)

@pytest.fixture
def snapshot(session, source) -> Snapshot:
    snapshot = Snapshot(source=source.code, status=SnapshotStatus.SUCCESS)

    snapshot_repository = SnapshotRepository(session)

    return snapshot_repository.create(snapshot)

@pytest.fixture
def snapshot_game(session, game, snapshot) -> SnapshotGame:
    snapshot_game = SnapshotGame(snapshot_id=snapshot.id, game_id=game.id, playtime_minutes=100)

    snapshot_game_repository = SnapshotGameRepository(session)

    return snapshot_game_repository.create(snapshot_game)

