import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

from infrastructure.logging_config import LoggingConfig


class Logger:
    """
    Lightweight wrapper around Python’s logging module used by the pipeline.

    Configures a single logger instance with console and rotating file handlers.
    The logger is intended to be created once by the Orchestrator and shared across
    all pipeline processors.
    """
    def __init__(self, name: str, log_file_path: Path,
                 logger_config: LoggingConfig
    ) -> None:
        self.logger = logging.getLogger(name)
        self.log_file_path = log_file_path
        self.logger_config = logger_config


        if not self.logger.handlers:
            self._configure_logger()

    def _configure_logger(self) -> None:
        self.logger.setLevel(self.logger_config.level)

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        )

        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        console_handler.setLevel(
            self.logger_config.console_level
            if self.logger_config.console_level is not None
            else self.logger_config.level
        )

        self.log_file_path.parent.mkdir(parents=True, exist_ok=True)
        file_handler = RotatingFileHandler(
            filename=self.log_file_path,
            maxBytes=self.logger_config.max_bytes,
            backupCount=self.logger_config.backup_count,
            encoding="utf-8"
        )
        file_handler.setFormatter(formatter)
        file_handler.setLevel(
            self.logger_config.file_level
            if self.logger_config.file_level is not None
            else self.logger_config.level
        )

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

