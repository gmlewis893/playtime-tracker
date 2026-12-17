from playtime_tracker.processors.statistics import StatisticsProcessor
from playtime_tracker.database.connection import SessionLocal
from playtime_tracker.database.repositories.snapshot import SnapshotRepository
from playtime_tracker.database.repositories.snapshot_game import SnapshotGameRepository
from playtime_tracker.database.repositories.source import SourceRepository
from playtime_tracker.database.repositories.playtime_delta import PlaytimeDeltaRepository


with SessionLocal.begin() as session:
    source_repository = SourceRepository(session)
    snapshot_repository = SnapshotRepository(session)
    snapshot_game_repository = SnapshotGameRepository(session)
    playtime_delta_repository = PlaytimeDeltaRepository(session)

    processor = StatisticsProcessor(
        source_repository=source_repository,
        snapshot_repository=snapshot_repository,
        snapshot_game_repository=snapshot_game_repository,
        playtime_delta_repository=playtime_delta_repository
    )

    processor.compute_deltas()

