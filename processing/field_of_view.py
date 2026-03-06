from core.measure.resolution import Resolution
from dataclasses import dataclass

@dataclass(frozen=True)
class FieldOfView:
    resolution: Resolution
    microns_per_pixel: float
