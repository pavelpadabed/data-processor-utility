from pathlib import Path
from dataclasses import dataclass

@dataclass(frozen=True)
class InputConfig:
    input_path: Path

