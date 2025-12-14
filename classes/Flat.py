from .residential import Residential


class Flat(Residential):
    """
    Клас житлового приміщення = квартира
    Додатково присутній атрибут балкону
    """
    __type_realty = "Flat"

    def __init__(self, area, rooms, address, owner, cost, kitchen_area, rooms_area, renovation_status, gallery: bool):
        """
        :param area: полоща житла
        :param rooms: кількість кімнат
        :param address: адреса розміщення
        :param owner: власник
        :param cost: ціна
        :param kitchen_area: Площа кухні
        :param rooms_area: Площа кімнат формату list
        :param renovation_status: Стан ремонту
        :param gallery: Наявність балкону
        """
        super().__init__(area, rooms, address, owner, cost, kitchen_area, rooms_area, renovation_status)
        self._gallery = gallery

    @property
    def gallery(self):
        return self._gallery

    def get_type(self):
        return self.__type_realty
