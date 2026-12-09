from dataclasses import dataclass

@dataclass
class Game:
    source : str
    external_id : str
    name : str
    id : int | None = None

