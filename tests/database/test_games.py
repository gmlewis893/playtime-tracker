import pytest

from playtime_tracker.models.game import Game
from playtime_tracker.database.models.source import SourceModel
from playtime_tracker.database.repositories.games import GameRepository


def test_create_game(session):
    # Arrange: create a source
    source = SourceModel(
        code="steam",
        name="Steam"
    )

    session.add(source)
    session.commit()

    repository = GameRepository(session)

    game = Game(
        source="steam",
        external_id="730",
        name="Counter-Strike 2"
    )

    # Act
    saved_game = repository.create(game)
    session.commit()

    # Assert
    assert saved_game.id is not None
    assert saved_game.source == "steam"
    assert saved_game.external_id == "730"
    assert saved_game.name == "Counter-Strike 2"


def test_get_game_by_id(session):

    source = SourceModel(code="steam", name="Steam")
    session.add(source)
    session.commit()

    repository = GameRepository(session)

    game = Game(
        source="steam",
        external_id="730",
        name="Counter-Strike 2"
    )

    saved_game = repository.create(game)
    session.commit()

    retrieved_game = repository.get_by_id(saved_game.id)

    assert retrieved_game is not None
    assert retrieved_game.name == "Counter-Strike 2"


def test_create_game_with_unknown_source(session):

    repository = GameRepository(session)

    game = Game(
        source="unknown",
        external_id="123",
        name="Example Game"
    )

    with pytest.raises(ValueError):
        repository.create(game)
