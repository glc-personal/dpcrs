from dataclasses import dataclass

@dataclass(frozen=True)
class Centimeter:
    value: float

    def __post_init__(self) -> None:
        if not isinstance(self.value, (int, float)):
            raise TypeError("Centimeter value must be a number")

    def __float__(self) -> float:
        return float(self.value)

    def __add__(self, other: Centimeter) -> Centimeter:
        return Centimeter(self.value + other.value)

    def __sub__(self, other: Centimeter) -> Centimeter:
        return Centimeter(self.value - other.value)

    def __lt__(self, other: Centimeter) -> bool:
        return self.value < other.value

    def __gt__(self, other: Centimeter) -> bool:
        return self.value > other.value

    def __le__(self, other: Centimeter) -> bool:
        return self.value <= other.value

    def __ge__(self, other: Centimeter) -> bool:
        return self.value >= other.value

    def __str__(self) -> str:
        return f"{self.value} cm"