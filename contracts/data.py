from dataclasses import dataclass

@dataclass
class Data:
    """
    Stores users record that travel through pipeline.
    """
    records: list[dict[str, str]]