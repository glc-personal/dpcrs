from dataclasses import dataclass

from core.measure.length.millimeter import Millimeter


@dataclass(frozen=True)
class CartridgeMeasurements:
    """
    Cartridge measurements class
    """
    lane_length: Millimeter             # Length of a cartridge lane in millimeters
    lane_width: Millimeter              # Width of a cartridge lane in millimeters
    lane_gap_width: Millimeter          # With of the gap between two lanes in millimeters
    left_bezel_length: Millimeter       # Length of the left side bezel of the cartridge
    right_bezel_length: Millimeter      # Length of the right side bezel of the cartridge
    top_bezel_width: Millimeter         # Width of the top bezel
    bottom_bezel_width: Millimeter      # Width of the bottom bezel