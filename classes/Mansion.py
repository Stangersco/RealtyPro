from .residential import Residential


class Mansion(Residential):
    """
    Клас житлового приміщення = особняк
    Додатково присутній атрибут розмір саду
    """
    __type_realty = "Mansion"

    def __init__(self, area, rooms, address, owner, cost, kitchen_area, rooms_area, renovation_status,
                 garden_size: int):
        """
        :param area: Полоща житла
        :param rooms: Кількість кімнат
        :param address: Адреса розміщення
        :param owner: Власник
        :param cost: Ціна
        :param kitchen_area: Площа кухні
        :param rooms_area: Площа кімнат формату list
        :param renovation_status: Стан ремонту
        :param garden_size: Розмір саду
        """
        super().__init__(area, rooms, address, owner, cost, kitchen_area, rooms_area, renovation_status)
        self._garden_size = garden_size

    @property
    def garden_size(self):
        return self._garden_size

    def get_type(self):
        return self.__type_realty
