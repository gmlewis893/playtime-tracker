import pytest
import time
from datetime import datetime, timedelta, timezone

from playtime_tracker.models.snapshot import Snapshot
from playtime_tracker.models.snapshot import SnapshotStatus
from playtime_tracker.database.models.snapshot import SnapshotModel
from playtime_tracker.database.models.source import SourceModel
from playtime_tracker.database.repositories.snapshot import SnapshotRepository


def test_create(session):
    source = SourceModel(
        name="Steam",
        code="steam"
    )

    session.add(source)
    session.flush()

    repository = SnapshotRepository(session)

    snapshot = Snapshot(
        source=source.code,
        status=SnapshotStatus.SUCCESS
    )

    saved_snapshot = repository.create(snapshot)
    session.commit()

    assert saved_snapshot.id is not None
    assert saved_snapshot.source == source.code
    assert saved_snapshot.collected_at is not None
    assert saved_snapshot.status == SnapshotStatus.SUCCESS

def test_get_by_id(session):
    source = SourceModel(
        name="Steam",
        code="steam"
    )

    session.add(source)
    session.flush()

    repository = SnapshotRepository(session)

    snapshot = Snapshot(
        source=source.code,
        status=SnapshotStatus.SUCCESS
    )

    saved_snapshot = repository.create(snapshot)
    session.commit()

    retrieved_snapshot = repository.get_by_id(saved_snapshot.id)

    assert retrieved_snapshot is not None
    assert retrieved_snapshot.status == SnapshotStatus.SUCCESS

def test_create_with_unknown_source(session):
    repository = SnapshotRepository(session)

    snapshot = Snapshot(
        source="unkown",
        status=SnapshotStatus.SUCCESS
    )

    with pytest.raises(ValueError):
        repository.create(snapshot)

def test_udpate_status(session):
    source = SourceModel(
        name="Steam",
        code="steam"
    )

    session.add(source)
    session.flush()

    repository = SnapshotRepository(session)

    snapshot = Snapshot(
        source=source.code,
        status=SnapshotStatus.SUCCESS
    )

    saved_snapshot = repository.create(snapshot)
    session.commit()

    updated_snapshot = repository.update_status(
        id=saved_snapshot.id,
        status=SnapshotStatus.FAILED
    )

    assert updated_snapshot is not None
    assert updated_snapshot.status == SnapshotStatus.FAILED

def test_get_latest(session):
    source = SourceModel(
        name="Steam",
        code="steam"
    )

    session.add(source)
    session.flush()

    repository = SnapshotRepository(session)

    snapshot = Snapshot(
        source=source.code,
        status=SnapshotStatus.SUCCESS,
    )

    saved_snapshot1 = repository.create(snapshot)
    saved_snapshot2 = repository.create(snapshot)
    session.commit()

    assert saved_snapshot1.id != saved_snapshot2.id
    assert saved_snapshot1.collected_at is not None
    assert saved_snapshot2.collected_at is not None

    latest_snapshot = repository.get_latest_successful_by_source(source.code)

    assert latest_snapshot is not None
    assert latest_snapshot.id == saved_snapshot2.id

def test_get_previous(session, source, snapshot, snapshot2):
    repository = SnapshotRepository(session)

    previous_snapshot = repository.get_previous_successful(snapshot2.id)

    assert previous_snapshot is not None
    assert previous_snapshot.id == snapshot.id

