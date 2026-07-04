import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path


class Logger:
    """
    Lightweight wrapper around Python’s logging module used by the pipeline.

    Configures a single logger instance with console and rotating file handlers.
    The logger is intended to be created once by the Orchestrator and shared across
    all pipeline processors.
    """
    def __init__(self, name: str, log_file_path: Path,
                 log_level: int, console_level: int,
                 file_level: int, max_bytes: int,
                 backup_count: int
    ) -> None:
        self.logger = logging.getLogger(name)
        self.logger_level = log_level
        self.log_file_path = log_file_path
        self.console_level = console_level
        self.file_level = file_level
        self.max_bytes = max_bytes
        self.backup_count = backup_count


        if not self.logger.handlers:
            self._configure_logger()

    def _configure_logger(self) -> None:
        self.logger.setLevel(self.logger_level)

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        )

        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        console_handler.setLevel(self.console_level)

        self.log_file_path.parent.mkdir(parents=True, exist_ok=True)
        file_handler = RotatingFileHandler(
            filename=self.log_file_path,
            maxBytes=self.max_bytes,
            backupCount=self.backup_count,
            encoding="utf-8"
        )
        file_handler.setFormatter(formatter)
        file_handler.setLevel(self.file_level)

        self.logger.addHandler(console_handler)
        self.logger.addHandler(file_handler)

        self.logger.propagate = False

    def debug(self, message: str) -> None:
        self.logger.debug(message)

    def info(self, message: str) -> None:
        self.logger.info(message)

    def warning(self, message: str) -> None:
        self.logger.warning(message)

    def error(self, message: str) -> None:
        self.logger.error(message)

    def critical(self, message: str) -> None:
        self.logger.critical(message)

    def exception(self, message: str) -> None:
        self.logger.exception(message)

