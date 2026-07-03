from pathlib import Path
from dataclasses import dataclass

@dataclass
class Metadata:
    """
    Stores info about processed source file.
    """
    source_path: Path
