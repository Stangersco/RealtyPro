from .realty import Realty


class Shop:
    def __init__(self):
        self.__private_realty = list()
        self._realty = list()

    @property
    def realty(self):
        return self._realty

    def add_realty(self, realty: Realty):
        self.__private_realty.append(realty)

    def remove_realty(self, position: int):
        self.__private_realty.remove(position)

    def sort(self, key: str, reverse=False):
        pass

    def get_max_area(self):
        return 1

    def get_min_area(self):
        return 0