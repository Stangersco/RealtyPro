from .residential import Residential


class Apartment(Residential):
    """
    Клас житлового приміщення = апартаменти
    Додатково присутній атрибут кількості поверхів
    """
    __type_realty = "Apartment"

    def __init__(self, area, rooms, address, owner, cost, kitchen_area, rooms_area, renovation_status, floors):
        """
        :param area: Полоща житла
        :param rooms: Кількість кімнат
        :param address: Адреса розміщення
        :param owner: Власник
        :param cost: Ціна
        :param kitchen_area: Площа кухні
        :param rooms_area: Площа кімнат формату list
        :param renovation_status: Стан ремонту
        :param floors: Кількість поверхів
        """
        super().__init__(area, rooms, address, owner, cost, kitchen_area, rooms_area, renovation_status)
        self._floors = floors

    @property
    def floors(self):
        return self._floors

    def get_type(self):
        return self.__type_realty
