from playtime_tracker.database.connection import SessionLocal
from playtime_tracker.database.repositories.source import SourceRepository
from playtime_tracker.database.repositories.snapshot import SnapshotRepository
from playtime_tracker.database.repositories.snapshot_game import SnapshotGameRepository
from playtime_tracker.database.repositories.playtime_delta import PlaytimeDeltaRepository
from playtime_tracker.models.playtime_delta import PlaytimeDelta


class StatisticsProcessor:
    def __init__(self,
        source_repository: SourceRepository,
        snapshot_repository: SnapshotRepository,
        snapshot_game_repository: SnapshotGameRepository,
        playtime_delta_repository: PlaytimeDeltaRepository
    ):
        self.source_repository = source_repository
        self.snapshot_repository = snapshot_repository
        self.snapshot_game_repository = snapshot_game_repository
        self.playtime_delta_repository = playtime_delta_repository

    def compute_deltas(self):
        sources = self.source_repository.get_all()

        for source in sources:
            latest_snapshot = self.snapshot_repository.get_latest_successful_by_source(source.code)

            if latest_snapshot is None:
                continue

            previous_snapshot = self.snapshot_repository.get_previous_successful(latest_snapshot.id)

            if previous_snapshot is None:
                continue

            snapshot_games = self.snapshot_game_repository.get_all_by_snapshot(latest_snapshot.id)

            for snapshot_game in snapshot_games:
                previous_snapshot_game = self.snapshot_game_repository.get_by_snapshot_and_game(
                    snapshot_id=previous_snapshot.id,
                    game_id=snapshot_game.game_id
                )

                if previous_snapshot_game is None:
                    continue

                playtime_minutes = snapshot_game.playtime_minutes - previous_snapshot_game.playtime_minutes

                if playtime_minutes < 0:
                    print(f"ERROR: negative playtime, snapshot_game: {snapshot_game}, previous_snapshot_game: {previous_snapshot_game}")
                    continue

                if playtime_minutes == 0:
                    continue

                self.playtime_delta_repository.create(
                    PlaytimeDelta(
                        current_snapshot_game_id=snapshot_game.id,
                        previous_snapshot_game_id=previous_snapshot_game.id,
                        playtime_minutes=playtime_minutes
                    )
                )

