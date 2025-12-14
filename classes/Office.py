from .nonresidential import NonResidential


class Office(NonResidential):
    """
    Дочірній клас NonResidential
    Реалізує нежитлову нерухомість: Офіс
    """
    __type_realty = "Office"

    def __init__(self, area, rooms, address, owner, cost, purpose, floors: int):
        """
        :param area: полоща житла
        :param rooms: кількість кімнат
        :param address: адреса розміщення
        :param owner: власник
        :param cost: ціна
        :param purpose: Призначення приміщення
        :param floors: Кількість поверхів
        """
        super().__init__(area, rooms, address, owner, cost, purpose)
        self._floors = floors

    @property
    def floors(self):
        return self._floors

    def get_type(self):
        return self.__type_realty
