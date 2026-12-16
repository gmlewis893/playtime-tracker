import pytest

from playtime_tracker.database.repositories.playtime_delta import PlaytimeDeltaRepository
from playtime_tracker.database.repositories.snapshot import SnapshotRepository
from playtime_tracker.database.repositories.snapshot_game import SnapshotGameRepository
from playtime_tracker.models.playtime_delta import PlaytimeDelta
from playtime_tracker.models.snapshot import Snapshot
from playtime_tracker.models.snapshot import SnapshotStatus
from playtime_tracker.models.snapshot_game import SnapshotGame

def create_snapshot(session, source):
    snapshot = Snapshot(
        source=source.code,
        status=SnapshotStatus.SUCCESS
    )

    repository = SnapshotRepository(session)

    return repository.create(snapshot)

def create_snapshot_game(session, game, snapshot):
    snapshot_game = SnapshotGame(
        snapshot_id=snapshot.id,
        game_id=game.id,
        playtime_minutes=120
    )

    repository = SnapshotGameRepository(session)

    return repository.create(snapshot_game)


def test_create(session, source, game, snapshot, snapshot_game):
    current_snapshot = create_snapshot(session, source)
    current_snapshot_game = create_snapshot_game(session, game, current_snapshot)

    playtime_delta = PlaytimeDelta(
        current_snapshot_game_id=current_snapshot_game.id,
        previous_snapshot_game_id=snapshot_game.id,
        playtime_minutes=current_snapshot_game.playtime_minutes - snapshot_game.playtime_minutes
    )

    repository = PlaytimeDeltaRepository(session)

    saved_playtime_delta = repository.create(playtime_delta)

    assert saved_playtime_delta is not None
    assert saved_playtime_delta.playtime_minutes == current_snapshot_game.playtime_minutes - snapshot_game.playtime_minutes

def test_get_by_id(session):
    pass

def test_get_latest_by_game(session):
    pass

def test_get_all_by_game(session):
    pass

def test_get_all_by_snapshot(session):
    pass
