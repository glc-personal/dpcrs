from dataclasses import dataclass
from core.measure.length.centimeter import Centimeter
from dpcr.partition import PartitionType

@dataclass(frozen=True)
class CartridgeLane:
    """
    Cartridge Lane class
    """
    partition_type: PartitionType
    length: Centimeter
    width: Centimeter
