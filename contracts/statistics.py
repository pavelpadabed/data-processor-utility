from dataclasses import dataclass

@dataclass
class Statistics:
    """
    Collects statistics from pipeline stages, which ReportProcessor uses
    to generate the final report.
    """
    input_rows: int = 0
    invalid_rows: int = 0
    normalized_fields: int = 0
    duplicates_removed: int = 0
    output_rows: int = 0
