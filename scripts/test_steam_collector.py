import os

from dotenv import load_dotenv

from playtime_tracker.collectors.steam import SteamCollector

load_dotenv()

game_repository = ""
snapshot_repository = ""
source_repository = ""

collector = SteamCollector(
    game_repository,
    snapshot_repository,
    source_repository,
    os.getenv("STEAM_API_KEY"),
    os.getenv("STEAM_ID")
)

collector.collect()