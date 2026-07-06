from dataclasses import dataclass
import logging

@dataclass(frozen=True)
class LoggingConfig:
    max_bytes: int = 10 * 1024 * 1024
    backup_count: int = 5
    level: int = logging.INFO
    console_level: int | None = None
    file_level: int | None = None