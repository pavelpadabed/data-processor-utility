import csv
from typing import Iterator, Any
from pathlib import Path

from contracts.pipeline_context import PipelineContext
from infrastructure.logger import Logger
from exceptions.custom_exceptions import EmptyFileError, CSVParsingError

class ReadProcessor:
    def __init__(self, logger: Logger) -> None:
        self.logger = logger

    def process(self, context: PipelineContext) -> None:
        self.logger.info("ReadProcessor started.")
        path = context.metadata.source_path
        batch = self._read_csv(path)
        rows_count = len(batch)
        context.data.records = batch
        context.statistics.input_rows = rows_count
        self.logger.info(
            f"ReadProcessor completed. "
            f"Records loaded:{rows_count}. Source: {path.name}")


    def _read_csv(self, path: Path) -> list[dict[str, str]]:
        with open(path, "r", encoding="utf-8", newline="") as f:
            sample = f.read(1024)

            if not sample.strip():
                raise EmptyFileError(f"Empty CSV file: {path.name}")

            for dialect in self._get_dialect_candidates(sample):
                try:
                    f.seek(0)
                    reader = csv.DictReader(f, dialect=dialect)
                    rows = list(reader)
                    return rows
                except csv.Error:
                    pass

        self._logger.exception(f"Failed to parse CSV file: {path.name}")

        raise CSVParsingError(f"Failed to parse CSV file: {path.name}")

    def _get_dialect_candidates(self, sample: str) -> Iterator[Any]:
        try:
            sniffed = csv.Sniffer().sniff(sample)
            yield sniffed
        except csv.Error:
            pass
        yield csv.excel
        yield csv.excel_tab