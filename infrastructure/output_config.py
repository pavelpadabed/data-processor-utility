from pathlib import Path
from dataclasses import dataclass

@dataclass(frozen=True)
class OutputConfig:
    output_path: Path