import requests
import os

from playtime_tracker.collectors.base import BaseCollector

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
        source = self.source_repository.get_by_code("steam")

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

        for game in data["response"]["games"]:
            hours = game["playtime_forever"] / 60
            print(game["name"], round(hours, 2), "hours")
