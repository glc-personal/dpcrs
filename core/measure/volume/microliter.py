from dataclasses import dataclass

@dataclass(frozen=True)
class Microliter:
    value: float

    def __post_init__(self) -> None:
        if not isinstance(self.value, (int, float)):
            raise TypeError("Microliter value must be a number")

    def __float__(self) -> float:
        return float(self.value)

    def __add__(self, other: Microliter) -> Microliter:
        return Microliter(self.value + other.value)

    def __sub__(self, other: Microliter) -> Microliter:
        return Microliter(self.value - other.value)

    def __lt__(self, other: Microliter) -> bool:
        return self.value < other.value
    def __gt__(self, other: Microliter) -> bool:
        return self.value > other.value
    def __le__(self, other: Microliter) -> bool:
        return self.value <= other.value
    def __ge__(self, other: Microliter) -> bool:
        return self.value >= other.value

    def __str__(self) -> str:
        return f"{self.value} uL"
