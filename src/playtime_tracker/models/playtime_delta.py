from dataclasses import dataclass
from datetime import datetime


@dataclass
class PlaytimeDelta:
    current_snapshot_game_id: int
    previous_snapshot_game_id: int
    playtime_minutes: int
    id: int | None = None

