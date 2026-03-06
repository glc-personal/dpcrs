from collections.abc import Callable
from dpcr.channel import Channel
from core.measure.volume.nanoliter import Nanoliter
from dpcr.partition_position import PartitionPosition
from dpcr.partition_type import PartitionType

class Partition:
    """
    Class to represent a partition
    """
    def __init__(self, partition_id: int,
                 volume: Nanoliter,
                 channels: list[Channel],
                 partition_type: PartitionType) -> None:
        """
        Constructor
        :param partition_id:
        :param volume:
        :param channels:
        :param partition_type:
        """
        self._partition_id = partition_id
        self._volume = volume
        self._channels = channels
        self._partition_type = partition_type
        self._amplified = {c : False for c in channels}
        self._intensity = {c : 0 for c in channels}
        self._position = PartitionPosition.new()

    def place(self, pos: PartitionPosition) -> None:
        """
        Place the partition at a specific position
        :param pos: to be placed at
        :return:
        """
        self._position = pos

    def drift(self, x_drift: float, y_drift: float, z_drift: float) -> None:
        """
        Drift the partition
        :param x_drift:
        :param y_drift:
        :param z_drift:
        :return:
        """
        if self._position == PartitionPosition.new():
            raise RuntimeError(f"Partition (id={self._partition_id}) must be placed before it can drift. This can "
                               f"happen if {type(self).drift.__name__} is called before {self.place.__name__}")
        self._position += PartitionPosition(x_drift, y_drift, z_drift)

    def amplify(self, channel: Channel, amplification_function: Callable[[], [bool, float]]) -> None:
        """
        Amplify the partition
        :param channel: which channel to amplify
        :param amplification_function: amplification function which has no input parameters and returns a tuple (amplified, intensity)
        :return: None
        """
        self._amplified[channel], self._intensity[channel] = amplification_function()

    def __str__(self) -> str:
        """
        String representation
        :return:
        """
        s = f"{self._partition_id},{self._partition_type},{self._volume.value},{len(self._channels)},"
        for c in self._channels:
            s += f"{self._amplified[c]},{self._intensity[c]},"
        return s