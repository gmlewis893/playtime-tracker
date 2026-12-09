import pytest

from playtime_tracker.models.source import Source
from playtime_tracker.database.models.source import SourceModel
from playtime_tracker.database.repositories.source import SourceRepository


def test_create_source(session):
    # Arrange
    repository = SourceRepository(session)

    source = Source(
        name="Steam",
        code="steam"
    )

    # Act
    saved_source = repository.create(source)
    session.commit()

    # Assert
    assert saved_source.id is not None
    assert saved_source.name == "Steam"
    assert saved_source.code == "steam"


def test_get_source_by_id(session):
    repository = SourceRepository(session)

    source = Source(
        name="Steam",
        code="steam"
    )

    saved_source = repository.create(source)
    session.commit()

    retrieved_source = repository.get_by_id(saved_source.id)

    assert retrieved_source is not None
    assert retrieved_source.name == "Steam"


def test_get_source_by_id(session):
    repository = SourceRepository(session)

    source = Source(
        name="Steam",
        code="steam"
    )

    saved_source = repository.create(source)
    session.commit()

    retrieved_source = repository.get_by_code(saved_source.code)

    assert retrieved_source is not None
    assert retrieved_source.name == "Steam"
