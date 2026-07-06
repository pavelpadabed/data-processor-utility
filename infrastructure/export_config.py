from dataclasses import dataclass

from infrastructure.export_format import ExportFormat

@dataclass(frozen=True)
class ExportConfig:
    formats: frozenset[ExportFormat]