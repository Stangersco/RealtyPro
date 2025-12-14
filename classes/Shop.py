from .realty import Realty


class Shop:
    """
    Реалізує функціонал магазину.
    """
    def __init__(self):
        self._private_realty = list()  # Зберігає всі доступні для покупки об'єкти
        self._realty = list()  # Зберігає тільки ті об'єкти які необхідно відобразити

    @property
    def realty(self):
        return self._realty

    def add_realty(self, id_, realty: Realty, image=''):
        """
        Додає об'єкт нерухомості в магазин
        :param id_: ІД об'єкти в базі данних
        :param realty: Об'єкт нерухомості
        :param image: Посилання на зображення об'єкта
        """
        temp = {
            'realty': realty,
            'realty_type': realty.get_type(),
            'id': id_,
            'image': image
        }

        self._private_realty.append(temp)
        self._realty = list(self._private_realty)

    def remove_realty(self, realty: Realty):
        """
        Видалаєм нерухомість з магазину по екземпляру класу
        """
        for index, rea in enumerate(self._private_realty):
            if rea.get("realty", None) == realty:
                del self._private_realty[index]
                break

        # видаляємо realty з списку котрий выдображається
        for index, rea in enumerate(self._realty):
            if rea.get("realty", None) == realty:
                del self._realty[index]
                break

    def sort(self, key: str, reverse=False):
        """
        Сортування магазину за ключем
        :param reverse: Порядок в якому сортуємо
        :param key: Словник з параметрами
        """
        match key:
            case "cost":
                self._realty.sort(key=lambda x: x.get("realty", None).cost)
            case "type":
                self._realty.sort(key=lambda x: x.get("realty", None).get_type())
            case "area":
                self._realty.sort(key=lambda x: x.get("realty", None).area)
            case "rooms":
                self._realty.sort(key=lambda x: x.get("realty", None).rooms)
            case "owner":
                self._realty.sort(key=lambda x: x.get("realty", None).owner)
            case "date":
                self._realty.sort(key=lambda x: x.get("id", 0))
            case "address":
                self._realty.sort(key=lambda x: x.get("realty", None).address)

        if reverse:
            self._realty.reverse()

    def search(self, requirements: dict):
        """
        Пошук об'єкту за параметрами
        :param requirements: вимоги/параметри пошуку
        """
        self._realty = list(self._private_realty)

        type_realty = requirements.get("type", 0)
        area = requirements.get("area", 0)
        rooms = requirements.get("rooms", 0)
        address = requirements.get("address", 0)
        owner = requirements.get("owner", 0)
        cost = requirements.get("cost", 0)

        remove_index = []

        for index, rea in enumerate(self._realty):
            if type_realty and type_realty != "All" and rea["realty"].get_type() != type_realty:
                remove_index.append(index)
                continue
            if area and rea["realty"].area != int(area):
                remove_index.append(index)
                continue
            if rooms and rea["realty"].rooms != int(rooms):
                remove_index.append(index)
                continue
            if address and rea["realty"].address != address:
                remove_index.append(index)
                continue
            if owner and rea["realty"].owner != owner:
                remove_index.append(index)
                continue
            if cost and rea["realty"].cost != int(cost):
                remove_index.append(index)
                continue

        for index in reversed(remove_index):
            del self._realty[index]

    def search_count_realty_owner(self, count_realty=3):
        """
        Шукаєм власників в яких є більше або рівно count_realty нерухомості
        :param count_realty: мінімальна кількість нерухомості яку ми шукаємо у власників
        """
        self._realty = list(self._private_realty)
        owner_count = {}

        for realty in self._realty:
            owner: str = realty["realty"].owner
            owner_count[owner] = owner_count.get(owner, 0) + 1

        multiple_realty_owners = [owner for owner, count in owner_count.items() if count >= count_realty]
        realty = [realty for realty in self._realty if realty["realty"].owner in multiple_realty_owners]
        self._realty = realty

    def get_the_most_expensive(self):
        """
        Отримання об'єкта з найвищою ціною
        """
        self._realty = list(self._private_realty)

        if self._realty:
            the_most_expensive = self._realty[0]

            for rea in self._realty[1:]:
                if rea["realty"].cost > the_most_expensive["realty"].cost:
                    the_most_expensive = rea

            self._realty = (the_most_expensive, )

    def get_the_cheapest(self):
        """
        Отримання об'єкта з найнижчою ціною
        """
        self._realty = list(self._private_realty)

        if self._realty:
            the_cheapest = self._realty[0]

            for rea in self._realty[1:]:
                if rea["realty"].cost < the_cheapest["realty"].cost:
                    the_cheapest = rea

            self._realty = (the_cheapest, )

    def get_the_largest(self):
        """
        Отримання об'єкта з найвищою ціною
        """
        self._realty = list(self._private_realty)

        if self._realty:
            the_most_expensive = self._realty[0]

            for rea in self._realty[1:]:
                if rea["realty"].area > the_most_expensive["realty"].area:
                    the_most_expensive = rea

            self._realty = (the_most_expensive, )

    def get_the_smallest(self):
        """
        Отримання об'єкта з найнижчою ціною
        """
        self._realty = list(self._private_realty)

        if self._realty:
            the_cheapest = self._realty[0]

            for rea in self._realty[1:]:
                if rea["realty"].area < the_cheapest["realty"].area:
                    the_cheapest = rea

            self._realty = (the_cheapest, )

    def clear(self):
        self._private_realty = list()
        self._realty = list()

