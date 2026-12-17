import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from playtime_tracker.models.game import Game
from playtime_tracker.models.source import Source
from playtime_tracker.models.snapshot import Snapshot, SnapshotStatus
from playtime_tracker.models.snapshot_game import SnapshotGame
from playtime_tracker.models.playtime_delta import PlaytimeDelta
from playtime_tracker.database.base import Base
from playtime_tracker.database.repositories.game import GameRepository
from playtime_tracker.database.repositories.source import SourceRepository
from playtime_tracker.database.repositories.snapshot import SnapshotRepository
from playtime_tracker.database.repositories.snapshot_game import SnapshotGameRepository
from playtime_tracker.database.repositories.playtime_delta import PlaytimeDeltaRepository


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

    repository = SourceRepository(session)

    return repository.create(source)

@pytest.fixture
def game(session, source) -> Game:
    game = Game(source.code, external_id="730", name="Counter Strike")

    repository = GameRepository(session)

    return repository.create(game)

@pytest.fixture
def snapshot(session, source) -> Snapshot:
    snapshot = Snapshot(source=source.code, status=SnapshotStatus.SUCCESS)

    repository = SnapshotRepository(session)

    return repository.create(snapshot)

@pytest.fixture
def snapshot2(session, source) -> Snapshot:
    snapshot = Snapshot(source=source.code, status=SnapshotStatus.SUCCESS)

    repository = SnapshotRepository(session)

    return repository.create(snapshot)

@pytest.fixture
def snapshot_game(session, game, snapshot) -> SnapshotGame:
    snapshot_game = SnapshotGame(snapshot_id=snapshot.id, game_id=game.id, playtime_minutes=100)

    repository = SnapshotGameRepository(session)

    return repository.create(snapshot_game)

@pytest.fixture
def snapshot_game2(session, game, snapshot2) -> SnapshotGame:
    snapshot_game = SnapshotGame(snapshot_id=snapshot2.id, game_id=game.id, playtime_minutes=120)

    repository = SnapshotGameRepository(session)

    return repository.create(snapshot_game)

@pytest.fixture
def playtime_delta(session, snapshot_game, snapshot_game2):
    playtime_delta = PlaytimeDelta(
        current_snapshot_game_id=snapshot_game.id,
        previous_snapshot_game_id=snapshot_game2.id,
        playtime_minutes=snapshot_game2.playtime_minutes - snapshot_game.playtime_minutes
    )

    repository = PlaytimeDeltaRepository(session)

    return repository.create(playtime_delta)

