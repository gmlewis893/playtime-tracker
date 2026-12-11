import requests
import os

from playtime_tracker.collectors.base import BaseCollector
from playtime_tracker.models.source import Source
from playtime_tracker.models.Snapshot import Snapshot
from playtime_tracker.models.Snapshot import SnapshotStatus
from playtime_tracker.models.game import Game
from playtime_tracker.database.connection import SessionLocal

class SteamCollector(BaseCollector):

    API_URL = "https://api.steampowered.com/IPlayerService/GetOwnedGames/v1/"

    def __init__(
        self,
        game_repository,
        snapshot_repository,
        source_repository,
        api_key,
        steam_id
    ):
        self.game_repository = game_repository
        self.snapshot_repository = snapshot_repository
        self.source_repository = source_repository
        self.api_key = api_key
        self.steam_id = steam_id

    def collect(self):
        steam_games = self.fetch_library()

        with SessionLocal().begin() as session:
            source = self.source_repository.get_or_create(
                Source(name="Steam", code="steam")
            )

            snapshot = self.snapshot_repository.get_or_create(
                Snapshot(
                    source=source.code,
                    status=SnapshotStatus.SUCCESS
                )
            )

            for steam_game in steam_games:
                game = Game(
                    name=steam_game["name"],
                    external_id=str(steam_game["appid"]),
                    source=source.code
                )

                self.game_repository.get_or_create(game)

                # snapshot_game

    def fetch_library(self):
        api_key = os.environ.get("STEAM_API_KEY")
        steam_id = os.environ.get("STEAM_ID")

        params = {
            "key": api_key,
            "steamid": steam_id,
            "include_appinfo": True,
            "include_played_free_games": True
        }

        response = requests.get(self.API_URL, params=params)
        data = response.json()

        return data["response"]["games"]
