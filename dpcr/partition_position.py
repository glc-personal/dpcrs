from dataclasses import dataclass

@dataclass
class PartitionPosition:
    x: float
    y: float
    z: float

    @staticmethod
    def new() -> PartitionPosition:
        return None

    def __eq__(self, other: PartitionPosition) -> bool:
        return self.x == other.x and self.y == other.y and self.z == other.z

    def __add__(self, other: PartitionPosition) -> PartitionPosition:
        return PartitionPosition(self.x + other.x, self.y + other.y, self.z + other.z)