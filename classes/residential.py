from .realty import Realty


# Житлові приміщення
class Residential(Realty):
    def __init__(self, area, rooms, address, owner, cost,
                 kitchen_area: float, rooms_area: list, renovation_status: str):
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

    def get_more(self) -> dict:
        return {
            'kitchen_area': self._kitchen_area,
            'rooms_area': self._rooms_area,
            'renovation_status': self._renovation_status
        }


class Flat(Residential):
    """
    Клас житлового приміщення = квартира
    Додатково присутній атрибут балкону
    """
    def __init__(self, area, rooms, address, owner, cost, kitchen_area, rooms_area, renovation_status, gallery):
        super().__init__(area, rooms, address, owner, cost, kitchen_area, rooms_area, renovation_status)
        self._gallery = gallery

    @property
    def gallery(self):
        return self._gallery

    def get_more(self):
        more = super().get_more()
        more.update({
            'gallery': self._gallery
        })
        return more


class Mansion(Residential):
    def __init__(self, area, rooms, address, owner, cost, kitchen_area, rooms_area, renovation_status, garden_size):
        super().__init__(area, rooms, address, owner, cost, kitchen_area, rooms_area, renovation_status)
        self._garden_size = garden_size

    @property
    def garden_size(self):
        return self._garden_size

    def get_more(self):
        more = super().get_more()
        more.update({
            'garden_size': self._garden_size
        })
        return more


class Apartment(Residential):
    def __init__(self, area, rooms, address, owner, cost, kitchen_area, rooms_area, renovation_status, floor):
        super().__init__(area, rooms, address, owner, cost, kitchen_area, rooms_area, renovation_status)
        self._floor = floor
