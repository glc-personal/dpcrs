from dataclasses import dataclass

@dataclass(frozen=True)
class Nanoliter:
    value: float

    def __post_init__(self) -> None:
        if not isinstance(self.value, (int, float)):
            raise TypeError("Nanoliter value must be a number")

    def __float__(self) -> float:
        return float(self.value)

    def __add__(self, other: Nanoliter) -> Nanoliter:
        return Nanoliter(self.value + other.value)

    def __sub__(self, other: Nanoliter) -> Nanoliter:
        return Nanoliter(self.value - other.value)

    def __lt__(self, other: Nanoliter) -> bool:
        return self.value < other.value
    def __gt__(self, other: Nanoliter) -> bool:
        return self.value > other.value
    def __le__(self, other: Nanoliter) -> bool:
        return self.value <= other.value
    def __ge__(self, other: Nanoliter) -> bool:
        return self.value >= other.value

    def __str__(self) -> str:
        return f"{self.value} uL"
