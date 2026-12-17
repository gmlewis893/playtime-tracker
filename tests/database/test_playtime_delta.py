import pytest

from playtime_tracker.database.repositories.playtime_delta import PlaytimeDeltaRepository
from playtime_tracker.database.repositories.snapshot import SnapshotRepository
from playtime_tracker.database.repositories.snapshot_game import SnapshotGameRepository
from playtime_tracker.models.playtime_delta import PlaytimeDelta
from playtime_tracker.models.snapshot import Snapshot
from playtime_tracker.models.snapshot import SnapshotStatus
from playtime_tracker.models.snapshot_game import SnapshotGame

def create_snapshot(session, source_code):
    snapshot = Snapshot(
        source=source_code,
        status=SnapshotStatus.SUCCESS
    )

    repository = SnapshotRepository(session)

    return repository.create(snapshot)

def create_snapshot_game(session, game_id, snapshot_id):
    snapshot_game = SnapshotGame(
        snapshot_id=snapshot_id,
        game_id=game_id,
        playtime_minutes=150
    )

    repository = SnapshotGameRepository(session)

    return repository.create(snapshot_game)

def test_create(session, snapshot_game, snapshot_game2, playtime_delta):
    assert playtime_delta is not None
    assert playtime_delta.playtime_minutes == snapshot_game2.playtime_minutes - snapshot_game.playtime_minutes

def test_get_by_id(session, playtime_delta):
    repository = PlaytimeDeltaRepository(session)

    retrieved_playtime_delta = repository.get_by_id(playtime_delta.id)

    assert retrieved_playtime_delta is not None
    assert retrieved_playtime_delta.id == playtime_delta.id

def test_get_latest_by_game(session, source, game, snapshot_game, playtime_delta):
    current_snapshot = create_snapshot(session, source.code)
    current_snapshot_game = create_snapshot_game(session, game.id, current_snapshot.id)

    current_playtime_delta = PlaytimeDelta(
        current_snapshot_game_id=current_snapshot_game.id,
        previous_snapshot_game_id=snapshot_game.id,
        playtime_minutes=current_snapshot_game.playtime_minutes-snapshot_game.playtime_minutes
    )

    repository = PlaytimeDeltaRepository(session)

def test_get_all_by_game(session):
    pass

def test_get_all_by_snapshot(session):
    pass

