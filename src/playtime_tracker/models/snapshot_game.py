from dataclasses import dataclass

@dataclass
class SnapshotGame:
    snapshot_id: int
    game_id: int
    playtime_minutes: int
    id: int | None = None

