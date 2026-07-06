from dataclasses import dataclass

from infrastructure.input_config import InputConfig
from infrastructure.output_config import OutputConfig
from infrastructure.export_config import ExportConfig
from infrastructure.logging_config import LoggingConfig

@dataclass(frozen=True)
class Configuration:
    input_config: InputConfig
    output_config: OutputConfig
    export_config: ExportConfig
    logging_config: LoggingConfig