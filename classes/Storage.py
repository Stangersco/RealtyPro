from .nonresidential import NonResidential


class Storage(NonResidential):
    """
    Дочірній клас NonResidential
    Реалізує нежитлову нерухомість: Сховище
    """
    __type_realty = "Storage"

    def __init__(self, area, rooms, address, owner, cost, purpose, fridge: int):
        """
        :param area: полоща житла
        :param rooms: кількість кімнат
        :param address: адреса розміщення
        :param owner: власник
        :param cost: ціна
        :param purpose: Призначення приміщення
        :param fridge: Кількість холодильників в сховищі
        """
        super().__init__(area, rooms, address, owner, cost, purpose)
        self._fridge = fridge

    @property
    def fridge(self):
        return self._fridge

    def get_type(self):
        return self.__type_realty
