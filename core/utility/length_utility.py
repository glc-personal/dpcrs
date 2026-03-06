from core.measure.length.centimeter import Centimeter
from core.measure.length.micron import Micron
from core.measure.length.millimeter import Millimeter


class LengthUtility:
    @staticmethod
    def centimeter_to_millimeter(cm: Centimeter) -> Millimeter:
        return Millimeter(cm.value * 10)

    @staticmethod
    def centimeter_to_micron(cm: Centimeter) -> Micron:
        return Micron(cm.value * 10000)

    @staticmethod
    def millimeter_to_centimeter(mm: Millimeter) -> Centimeter:
        return Centimeter(mm.value / 10)

    @staticmethod
    def millimeter_to_micron(mm: Millimeter) -> Micron:
        return Micron(mm.value * 1000)

    @staticmethod
    def micron_to_centimeter(mm: Micron) -> Centimeter:
        return Centimeter(mm.value / 10000)

    @staticmethod
    def micron_to_millimeter(mm: Micron) -> Millimeter:
        return Millimeter(mm.value / 1000)