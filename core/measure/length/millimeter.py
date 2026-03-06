from dataclasses import dataclass

from core.measure.length.micron import Micron


@dataclass(frozen=True)
class Millimeter:
    value: float

    def __post_init__(self) -> None:
        if not isinstance(self.value, (int, float)):
            raise TypeError("Millimeter value must be a number")

    def to_micron(self) -> Micron:
        return Micron(self.value * 1000)

    def __float__(self) -> float:
        return float(self.value)

    def __add__(self, other: Millimeter) -> Millimeter:
        return Millimeter(self.value + other.value)

    def __sub__(self, other: Millimeter) -> Millimeter:
        return Millimeter(self.value - other.value)

    def __lt__(self, other: Millimeter) -> bool:
        return self.value < other.value

    def __gt__(self, other: Millimeter) -> bool:
        return self.value > other.value

    def __le__(self, other: Millimeter) -> bool:
        return self.value <= other.value

    def __ge__(self, other: Millimeter) -> bool:
        return self.value >= other.value

    def __str__(self) -> str:
        return f"{self.value} mm"