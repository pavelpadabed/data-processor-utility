from contracts.pipeline_context import PipelineContext
from infrastructure.logger import Logger

class ValidateProcessor:
    def __init__(self, logger: Logger) -> None:
        self.logger = logger

    def process(self, context: PipelineContext) -> None:
        self.logger.info("ValidateProcessor started.")
        records = context.data.records
        removed_rows, removed_fields = self._validate_records(records)
        context.statistics.removed_rows = removed_rows
        context.statistics.removed_fields = removed_fields
        self.logger.info(
            f"ValidateProcessor completed. "
            f"Removed rows: {removed_rows}. "
            f"Removed fields: {removed_fields}."
        )

    def _validate_records(
            self,
            records: list[dict[str, str]]
    ) -> tuple[int, int]:
        removed_rows = 0
        removed_fields = 0
        for record in list(records):
            for k, _ in list(record.items()):
                if not k:
                    record.pop(k)
                    removed_fields += 1
            if not record:
                records.remove(record)
                removed_rows += 1

        return (removed_rows, removed_fields)
