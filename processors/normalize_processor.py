from contracts.pipeline_context import PipelineContext
from infrastructure.logger import Logger

class NormalizeProcessor:
    def __init__(self, logger: Logger) -> None:
        self.logger = logger

    def process(self, context: PipelineContext) -> None:
        self.logger.info("NormalizeProcessor started.")
        records = context.data.records
        normalized_fields = self._normalize_records(records)
        context.statistics.normalized_fields = normalized_fields
        self.logger.info(
            f"NormalizeProcessor completed. "
            f"Normalized fields: {normalized_fields}."
        )

    def _normalize_records(
            self, records: list[dict[str, str]]
    ) -> int:
        normalized_fields = 0
        for i, record in enumerate(records):
            new_record = {}
            for k, v in record.items():
                new_k = k.strip()
                new_v = v.strip()
                if new_k != k or new_v != v:
                    normalized_fields += 1
                new_record[new_k] = new_v
            records[i] = new_record
        return normalized_fields

