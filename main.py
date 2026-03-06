from dpcr.channel import Channel
from consumables.cartridge_factory import CartridgeFactory
from consumables.cartridge_measurements import CartridgeMeasurements
from core.measure.length.millimeter import Millimeter
from core.measure.volume.nanoliter import Nanoliter
from processing.field_of_view import FieldOfView
from dpcr.partition import Partition
from dpcr.partition_type import PartitionType
from core.measure.resolution import Resolution

if __name__ == "__main__":
    channels = [Channel.Cy5, Channel.Fam, Channel.Hex, Channel.Cy5p5, Channel.Alexa405, Channel.Atto590]
    p = Partition(0, Nanoliter(10), channels, PartitionType.Droplet)
    print(p)
    res = Resolution(1024, 1024)
    fov = FieldOfView(res, 10.1)

    num_of_lanes = 8
    cartridge_measurements = CartridgeMeasurements(Millimeter(93),
                                                   Millimeter(17),
                                                   Millimeter(0.5),
                                                   Millimeter(0.5),
                                                   Millimeter(0.5),
                                                   Millimeter(0.5),
                                                   Millimeter(0.5))
    cartridge = CartridgeFactory.build_droplet_cartridge(num_of_lanes,
                                       cartridge_measurements)

    # Load the cartridge with droplets