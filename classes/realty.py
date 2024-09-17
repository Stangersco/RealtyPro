class Realty:
    def __init__(self, area: float, rooms: int, address: str, owner: str, cost: float):
        self._area = area
        self._rooms = rooms
        self._address = address
        self._owner = owner
        self._cost = cost

    @property
    def area(self):
        return self._area

    @property
    def rooms(self):
        return self._rooms

    @property
    def address(self):
        return self._address

    @property
    def owner(self):
        return self._owner

    @property
    def cost(self):
        return self._cost


