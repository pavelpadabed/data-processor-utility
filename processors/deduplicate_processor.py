from contracts.pipeline_context import PipelineContext
from infrastructure.logger import Logger

class DeduplicateProcessor:
    def __init__(self, logger: Logger) -> None:
        self.logger = logger

    def process(self, context: PipelineContext) -> None:
        self.logger.info("DuplicateProcessor started.")
        records = context.data.records
        duplicate_rows = self._analyze_duplicates(records)
        context.statistics.duplicate_rows = duplicate_rows
        self.logger.info(
            f"DuplicateProcessor completed. "
            f"Duplicate rows found: {duplicate_rows}"
        )

    def _analyze_duplicates(
            self, records: list[dict[str, str]]
    ) -> int:
        seen = set()
        duplicates_count = 0
        for record in records:
            hashable_record = frozenset(record.items())
            if hashable_record in seen:
                duplicates_count += 1
            seen.add(hashable_record)
        return duplicates_count
