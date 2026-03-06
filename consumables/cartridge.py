from core.measure.length.centimeter import Centimeter
from core.measure.length.millimeter import Millimeter
from core.measure.volume.microliter import Microliter
from core.utility.length_utility import LengthUtility
from consumables.cartridge_lane import CartridgeLane
from dpcr.partition import PartitionType
from dataclasses import dataclass
from typing import TypeAlias

PointCM: TypeAlias = tuple[Centimeter, Centimeter]

@dataclass
class Cartridge:
    partition_type: PartitionType
    length: Centimeter
    width: Centimeter
    cartridge_lanes: list[CartridgeLane]
    cartridge_lane_offset: Millimeter

    def __post_init__(self) -> None:
        self.__validate_lanes()

    def count(self) -> int:
        """
        Count the number of cartridge lanes
        :return: number of cartridge lanes
        """
        return len(self.cartridge_lanes)

    def load(self, sample_volume: Microliter,
             partition_type: PartitionType,
             partition_volume_target: Microliter,
             partition_volume_delta: Microliter) -> None:
        # TODO: Load the cartridge (droplets -> get number of droplets from sample volume and partition volumes,
        # microwells -> if sample volume doesnt fill all microwells that's ok, but if too much sample volume that is bad
        return

    def __validate_lanes(self) -> None:
        """
        Validates the cartridge lanes
        :return: nothing
        """
        # ensure the lanes aren't bigger than the cartridge itself and lane widths + offset makes sense,
        # and that the partition type of the cartridge matches that of each lane
        width_of_all_lanes = Centimeter(0)
        for lane_idx, lane in enumerate(self.cartridge_lanes):
            if self.partition_type != lane.partition_type:
                raise ValueError(f"Lane {lane_idx} partition type ({lane.partition_type}) does not match the partition "
                                 f"type of the cartridge itself ({self.partition_type})")
            width_of_all_lanes += (lane.width
                                   + LengthUtility.millimeter_to_centimeter(self.cartridge_lane_offset))
            if lane.length > self.length:
                raise ValueError("Lane length must be less than the length of the cartridge lane")
            if lane.width > self.width:
                raise ValueError("Lane width must be less than the width of the cartridge lane")
        width_of_all_lanes -= LengthUtility.millimeter_to_centimeter(self.cartridge_lane_offset)
        if width_of_all_lanes > self.width:
            raise ValueError(f"Lane widths with offset between lanes totals {width_of_all_lanes} which is larger "
                             f"than the cartridge width ({self.width})")