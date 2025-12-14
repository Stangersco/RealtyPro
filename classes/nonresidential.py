from abc import ABC

from .realty import Realty


class NonResidential(Realty, ABC):
    """
    Абстрактний клас що є базовим для нежитлової нерухомості.
    """

    def __init__(self, area, rooms, address, owner, cost, purpose: str):
        """
        :param area: полоща житла
        :param rooms: кількість кімнат
        :param address: адреса розміщення
        :param owner: власник
        :param cost: ціна
        :param purpose: Призначення приміщення
        """
        super().__init__(area, rooms, address, owner, cost)
        self._purpose = purpose

    @property
    def purpose(self):
        return self._purpose
