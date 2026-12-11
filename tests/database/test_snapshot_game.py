import pytest

from playtime_tracker.models.snapshot_game import SnapshotGame
from playtime_tracker.models.game import Game
from playtime_tracker.models.snapshot import Snapshot
from playtime_tracker.models.snapshot import SnapshotStatus
from playtime_tracker.models.source import Source
from playtime_tracker.database.repositories.snapshot_game import SnapshotGameRepository
from playtime_tracker.database.repositories.game import GameRepository
from playtime_tracker.database.repositories.snapshot import SnapshotRepository
from playtime_tracker.database.repositories.source import SourceRepository

def helper_create_source(session):
    source = Source(name="Steam", code="steam")
    source_repository = SourceRepository(session)

    saved_source = source_repository.create(source)
    session.commit()

    return saved_source

def helper_create_game(session):
    game = Game(
        source="steam",
        external_id="730",
        name="Counter-Strike 2"
    )

    game_repository = GameRepository(session)

    saved_game = game_repository.create(game)
    session.commit()

    return saved_game

def helper_create_snapshot(session):
    snapshot = Snapshot(
        source="steam",
        status=SnapshotStatus.SUCCESS
    )

    snapshot_repository = SnapshotRepository(session)

    saved_snapshot = snapshot_repository.create(snapshot)
    session.commit()

    return saved_snapshot

def test_create(session):
    source = helper_create_source(session)
    game = helper_create_game(session)
    snapshot = helper_create_snapshot(session)

    snapshot_game = SnapshotGame(
       snapshot_id=snapshot.id,
       game_id=game.id,
       playtime_minutes=100
    )

    snapshot_game_repository = SnapshotGameRepository(session)

    saved_snapshot_game = snapshot_game_repository.create(snapshot_game)
    session.commit()

    assert saved_snapshot_game is not None
    assert saved_snapshot_game.playtime_minutes == 100
    assert saved_snapshot_game.snapshot_id == snapshot.id
    assert saved_snapshot_game.game_id == game.id
