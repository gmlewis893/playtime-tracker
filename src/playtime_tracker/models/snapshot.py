from dataclasses import dataclass
from datetime import datetime
from enum import Enum


@dataclass
class Snapshot:
    source : str
    status : SnapshotStatus
    id : int | None = None
    metadata : dict | None = None
    collected_at : datetime | None = None


class SnapshotStatus(str, Enum):
    SUCCESS = "success"
    FAILED = "failed"

