from dataclasses import dataclass

@dataclass(frozen=True)
class Micron:
    value: float

    def __post_init__(self) -> None:
        if not isinstance(self.value, (int, float)):
            raise TypeError("Micron value must be a number")

    def __float__(self) -> float:
        return float(self.value)

    def __add__(self, other: Micron) -> Micron:
        return Micron(self.value + other.value)

    def __sub__(self, other: Micron) -> Micron:
        return Micron(self.value - other.value)

    def __lt__(self, other: Micron) -> bool:
        return self.value < other.value
    def __gt__(self, other: Micron) -> bool:
        return self.value > other.value
    def __le__(self, other: Micron) -> bool:
        return self.value <= other.value
    def __ge__(self, other: Micron) -> bool:
        return self.value >= other.value

    def __str__(self) -> str:
        return f"{self.value} um"