from consumables.cartridge_lane import CartridgeLane
from consumables.cartridge_measurements import CartridgeMeasurements
from core.measure.length.micron import Micron
from core.measure.length.millimeter import Millimeter
from core.utility.length_utility import LengthUtility
from dpcr.partition import PartitionType
from consumables.cartridge import Cartridge

class CartridgeFactory:
    @staticmethod
    def build_droplet_cartridge(num_of_lanes: int,
              measurements: CartridgeMeasurements) -> Cartridge:
        """
        Build a droplet cartridge
        :param num_of_lanes: number of identical lanes in the cartridge
        :param measurements: measurements of cartridge
        :return: the cartridge
        """
        partition_type = PartitionType.Droplet
        lane_length = measurements.lane_length
        lane_width = measurements.lane_width
        lane_gap_width = measurements.lane_gap_width
        right_bezel_length = measurements.right_bezel_length
        left_bezel_length = measurements.left_bezel_length
        top_bezel_width = measurements.top_bezel_width
        bottom_bezel_width = measurements.bottom_bezel_width

        # create the lanes
        cartridge_lane = CartridgeLane(partition_type,
                                       LengthUtility.millimeter_to_centimeter(lane_length),
                                       LengthUtility.millimeter_to_centimeter(lane_width))
        cartridge_lanes = [cartridge_lane for _ in range(num_of_lanes)]

        # determine the cartridge length and width
        cartridge_length = LengthUtility.millimeter_to_centimeter(left_bezel_length + lane_length + right_bezel_length)
        cartridge_width = LengthUtility.millimeter_to_centimeter(top_bezel_width
                                                                 + Millimeter(num_of_lanes * lane_width.value)
                                                                 + Millimeter((num_of_lanes - 1) * lane_gap_width.value)
                                                                 + bottom_bezel_width)

        # create the cartridge
        cartridge = Cartridge(partition_type,
                              cartridge_length,
                              cartridge_width,
                              cartridge_lanes,
                              lane_gap_width)
        return cartridge

    @staticmethod
    def build_microwell_cartridge(num_of_lanes: int,
                                  num_of_microwell_rows_per_lane: int,
                                  num_of_microwell_columns_per_lane,
                                  measurements: CartridgeMeasurements) -> Cartridge:
        """
        Build a microwell cartridge
        :param num_of_lanes: number of cartridge lanes in the cartridge
        :param num_of_microwell_rows_per_lane: number of rows per lane
        :param num_of_microwell_columns_per_lane: number of columns per lane
        :param measurements: cartridge measurements
        :return: the cartridge
        """
        partition_type = PartitionType.Droplet
        lane_length = measurements.lane_length
        lane_width = measurements.lane_width
        lane_gap_width = measurements.lane_gap_width
        right_bezel_length = measurements.right_bezel_length
        left_bezel_length = measurements.left_bezel_length
        top_bezel_width = measurements.top_bezel_width
        bottom_bezel_width = measurements.bottom_bezel_width
        microwell_length = Micron(lane_length.value / num_of_microwell_columns_per_lane)
        microwell_height = Micron(lane_width.value / num_of_microwell_rows_per_lane)

        # create the lane

        raise NotImplemented("Microwell cartridge not implemented")