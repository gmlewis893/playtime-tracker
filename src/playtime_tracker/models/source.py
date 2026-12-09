from dataclasses import dataclass

@dataclass
class Source:
    name : str
    code : str
    id : int | None = None