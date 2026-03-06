from dataclasses import dataclass

@dataclass(frozen=True)
class Angle:
    value: float

    def __post_init__(self) -> None:
        if not isinstance(self.value, (int, float)):
            raise TypeError("Angle value must be a number.")

    def __float__(self) -> float:
        return float(self.value)