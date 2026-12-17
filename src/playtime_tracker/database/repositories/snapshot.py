from sqlalchemy import select
from sqlalchemy.orm import Session

from playtime_tracker.models.snapshot import Snapshot, SnapshotStatus
from playtime_tracker.models.source import Source
from playtime_tracker.database.models.snapshot import SnapshotModel
from playtime_tracker.database.models.source import SourceModel


class SnapshotRepository:
    def __init__(self, session: Session):
        self.session = session

    def create(self, snapshot: Snapshot) -> Snapshot:
        source = self.session.scalar(
            select(SourceModel).where(
                SourceModel.code == snapshot.source
            )
        )

        if source is None:
            raise ValueError(f"Unknown source: {snapshot.source}")

        db_snapshot = SnapshotModel(
            source_id=source.id,
            status=snapshot.status,
            metadata_json=snapshot.metadata
        )

        self.session.add(db_snapshot)
        self.session.flush()

        return self._to_domain(db_snapshot)

    def get_by_id(self, id: int) -> Snapshot | None:
        db_snapshot = self.session.get(SnapshotModel, id)

        if db_snapshot is None:
            return None

        return self._to_domain(db_snapshot)

    def update_status(self, id: int, status: SnapshotStatus) -> Snapshot:
        db_snapshot = self.session.get(SnapshotModel, id)

        if db_snapshot is None:
            raise ValueError(f"Snapshot not found: {id}")

        db_snapshot.status = status

        self.session.flush()

        return self._to_domain(db_snapshot)

    def get_latest_successful_by_source(self, source_code: str) -> Snapshot | None:
        source = self.session.scalar(
            select(SourceModel).where(
                SourceModel.code == source_code
            )
        )

        db_snapshot = self.session.scalar(
            select(SnapshotModel)
                .where(
                    SnapshotModel.source_id == source.id,
                    SnapshotModel.status == SnapshotStatus.SUCCESS
                )
                .order_by(
                    SnapshotModel.collected_at.desc(),
                    SnapshotModel.id.desc()
                )
                .limit(1)
        )

        if db_snapshot is None:
            return None

        return self._to_domain(db_snapshot)

    def get_previous_successful(self, current_snapshot_id: int) -> Snapshot | None:
        source = self.session.scalar(
            select(SourceModel)
            .join(SnapshotModel, SnapshotModel.source_id == SourceModel.id)
            .where(SnapshotModel.id == current_snapshot_id)
        )

        db_snapshot = self.session.scalar(
            select(SnapshotModel)
                .where(
                    SnapshotModel.source_id == source.id,
                    SnapshotModel.id < current_snapshot_id,
                    SnapshotModel.status == SnapshotStatus.SUCCESS
                )
                .order_by(
                    SnapshotModel.id.desc()
                )
                .limit(1)
        )

        if db_snapshot is None:
            return None

        return self._to_domain(db_snapshot)

    def _to_domain(self, db_snapshot: SnapshotModel) -> Snapshot:
        return Snapshot(
            source=db_snapshot.source.code,
            collected_at=db_snapshot.collected_at,
            status=db_snapshot.status,
            id=db_snapshot.id,
            metadata=db_snapshot.metadata_json
        )

