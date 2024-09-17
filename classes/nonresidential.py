from .realty import Realty


class NonResidential(Realty):
    def __init__(self, area, rooms, address, owner, cost, purpose: str):
        super().__init__(area, rooms, address, owner, cost)
        self._purpose = purpose

    @property
    def purpose(self):
        return self._purpose

    def get_stats(self):
        return {'purpose': self._purpose}
