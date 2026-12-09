import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from playtime_tracker.database.base import Base
from playtime_tracker.database.models import GameModel, SourceModel


@pytest.fixture
def session():
    engine = create_engine("sqlite:///:memory:")

    Base.metadata.create_all(engine)

    with Session(engine) as session:
        yield session

    engine.dispose()
