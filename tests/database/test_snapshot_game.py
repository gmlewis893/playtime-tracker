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


def create_game(session, source, name, external_id):
    repository = GameRepository(session)

    game = Game(source=source.code, external_id=external_id, name=name)

    return repository.create(game)

def create_snapshot(session, source):
    repository = SnapshotRepository(session)

    snapshot = Snapshot(
        source=source.code,
        status=SnapshotStatus.SUCCESS
    )

    return repository.create(snapshot)

def test_create(session, source, game, snapshot):
    snapshot_game = SnapshotGame(
       snapshot_id=snapshot.id,
       game_id=game.id,
       playtime_minutes=100
    )

    snapshot_game_repository = SnapshotGameRepository(session)

    saved_snapshot_game = snapshot_game_repository.create(snapshot_game)

    assert saved_snapshot_game is not None
    assert saved_snapshot_game.playtime_minutes == 100
    assert saved_snapshot_game.snapshot_id == snapshot.id
    assert saved_snapshot_game.game_id == game.id

def test_get_by_id(session, source, game, snapshot, snapshot_game):
    snapshot_game_repository = SnapshotGameRepository(session)

    retrieved_snapshot_game = snapshot_game_repository.get_by_id(snapshot_game.id)

    assert retrieved_snapshot_game is not None
    assert retrieved_snapshot_game.id == snapshot_game.id

def test_get_all_by_snapshot(session, source, game, snapshot, snapshot_game):
    game2 = create_game(session, source, "Half Life", "100")

    snapshot_game2 = SnapshotGame(
       snapshot_id=snapshot.id,
       game_id=game2.id,
       playtime_minutes=100
    )

    snapshot_game_repository = SnapshotGameRepository(session)
    saved_snapshot_game = snapshot_game_repository.create(snapshot_game2)

    retrieved_snapshot_games = snapshot_game_repository.get_all_by_snapshot(snapshot.id)

    assert len(retrieved_snapshot_games) == 2
    assert snapshot_game in retrieved_snapshot_games
    assert saved_snapshot_game in retrieved_snapshot_games


def test_get_all_by_game(session, source, game, snapshot, snapshot_game):
    snapshot2 = create_snapshot(session, source)

    snapshot_game2 = SnapshotGame(
        snapshot_id=snapshot2.id,
        game_id=game.id,
        playtime_minutes=120
    )

    repository = SnapshotGameRepository(session)
    saved_snapshot_game = repository.create(snapshot_game2)

    retrieved_snapshot_games = repository.get_all_by_game(game.id)

    assert len(retrieved_snapshot_games) == 2
    assert snapshot_game in retrieved_snapshot_games
    assert saved_snapshot_game in retrieved_snapshot_games

def test_get_latest_by_game(session, source, game, snapshot, snapshot_game):
    snapshot2 = create_snapshot(session, source)

    snapshot_game2 = SnapshotGame(
        snapshot_id=snapshot2.id,
        game_id=game.id,
        playtime_minutes=120
    )

    repository = SnapshotGameRepository(session)
    saved_snapshot_game = repository.create(snapshot_game2)

    latest_snapshot_game = repository.get_latest_by_game(game.id)

    assert latest_snapshot_game is not None
    assert latest_snapshot_game.id == saved_snapshot_game.id
    assert latest_snapshot_game.id != snapshot_game.id

