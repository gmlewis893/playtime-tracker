from dataclasses import dataclass
from datetime import datetime


@dataclass
class PlaytimeDelta:
    game_id: int
    snapshot_id: int
    previous_snapshot_id: int
    playtime_minutes: int
    id: int | None = None

