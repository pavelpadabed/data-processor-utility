from dataclasses import dataclass

from contracts.data import Data
from contracts.statistics import Statistics
from contracts.metadata import Metadata

@dataclass
class PipelineContext:
    """
    Shared contract passed through every pipeline stage.
    """
    data: Data
    statistics: Statistics
    metadata: Metadata