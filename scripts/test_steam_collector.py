import os

from dotenv import load_dotenv

from playtime_tracker.collectors.steam import SteamCollector
from playtime_tracker.database.connection import SessionLocal
from playtime_tracker.database.repositories.game import GameRepository
from playtime_tracker.database.repositories.snapshot import SnapshotRepository
from playtime_tracker.database.repositories.snapshot_game import SnapshotGameRepository
from playtime_tracker.database.repositories.source import SourceRepository

load_dotenv()

with SessionLocal.begin() as session:
    game_repository = GameRepository(session)
    snapshot_repository = SnapshotRepository(session)
    source_repository = SourceRepository(session)
    snapshot_game_repository = SnapshotGameRepository(session)

    collector = SteamCollector(
        game_repository=game_repository,
        snapshot_repository=snapshot_repository,
        source_repository=source_repository,
        snapshot_game_repository=snapshot_game_repository,
        api_key=os.getenv("STEAM_API_KEY"),
        steam_id=os.getenv("STEAM_ID")
    )

    collector.collect()

