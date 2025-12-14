from abc import ABC

from .realty import Realty


# Житлові приміщення
class Residential(Realty, ABC):
    """
    Абстрактний клас що є базовим для житлової нерухомості.
    """

    def __init__(self, area, rooms, address, owner, cost,
                 kitchen_area: int, rooms_area: list, renovation_status: str):
        """
        :param area: полоща житла
        :param rooms: кількість кімнат
        :param address: адреса розміщення
        :param owner: власник
        :param cost: ціна
        :param kitchen_area: Площа кухні
        :param rooms_area: Площа кімнат формату list
        :param renovation_status: Стан ремонту
        """

        super().__init__(area, rooms, address, owner, cost)
        self._kitchen_area = kitchen_area
        self._rooms_area = rooms_area
        self._renovation_status = renovation_status

    @property
    def rooms_area(self):
        return self._rooms_area

    @property
    def kitchen_area(self):
        return self._kitchen_area

    @property
    def renovation_status(self):
        return self._renovation_status
