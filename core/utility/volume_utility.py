from core.measure.volume.microliter import Microliter
from core.measure.volume.nanoliter import Nanoliter

class VolumeUtility:
    @staticmethod
    def microliter_to_nanoliter(ul: Microliter) -> Nanoliter:
        return Nanoliter(ul.value * 1000)

    @staticmethod
    def nanoliter_to_microliter(nl: Nanoliter) -> Microliter:
        return Microliter(nl.value / 1000)