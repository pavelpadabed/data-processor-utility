import csv
from typing import Iterator
from pathlib import Path

from contracts.pipeline_context import PipelineContext
from infrastructure.logger import Logger
from exceptions.custom_exceptions import EmptyFileError, CSVParsingError

class ReadProcessor:
    def __init__(self, logger: Logger) -> None:
        self._logger = logger

    def process(self, context: PipelineContext) -> PipelineContext:
        path = context.metadata.source_path
        batch = self._read_csv(path)
        rows_count = len(batch)
        context.data.records = batch
        context.statistics.input_rows = rows_count
        self._logger.info(f"Read {rows_count} records from {path.name}")

        return context

    def _read_csv(self, path: Path) -> list[dict[str, str]]:
        with open(path, "r", encoding="utf-8", newline="") as f:
            sample = f.read(1024)

            if not sample.strip():
                raise EmptyFileError(f"Empty file: {path}")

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

    def _get_dialect_candidates(self, sample: str):
        try:
            sniffed = csv.Sniffer().sniff(sample)
            yield sniffed
        except csv.Error:
            pass
        yield csv.excel
        yield csv.excel_tab