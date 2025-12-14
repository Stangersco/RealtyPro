import json
import os
from datetime import datetime

from classes import Flat, Mansion, Apartment, Storage, Office
from classes.nonresidential import NonResidential
from classes.realty import Realty
from classes.residential import Residential


class DataBase:
    """
    Клас реалізує зв'язок з файлом,
    і отримання з нього інформації.
    """
    def __init__(self, file_path: str, file_log_path: str):
        """
        :param file_path: Посилання на файл для збереження даних
        """
        self._file_path = file_path
        self._file_log_path = file_log_path
        self._data = []
        self._log = []
        self._load_data()
        self._load_log()

    def _load_log(self):
        if os.path.exists(self._file_log_path):
            with open(self._file_log_path, 'r', encoding='utf-8') as file:
                content = file.read()
                if content:
                    self._log = json.loads(content)

    def _load_data(self):
        if os.path.exists(self._file_path):
            with open(self._file_path, 'r', encoding='utf-8') as file:
                content = file.read()
                if content:
                    self._data = json.loads(content)

    def _save_data(self):
        """Зберігає дані у файл."""
        with open(self._file_path, 'w', encoding='utf-8') as file:
            json.dump(self._data, file, ensure_ascii=False, indent=4)

    def _add_log(self, realty_id: int, description: str):
        """Додає лог про створення нерухомості."""
        date = datetime.now().strftime('%Y/%m/%d/%H:%M')
        log_entry = {'date': date, 'id': realty_id, 'DataBase': self._file_path, 'description': description}
        self._log.append(log_entry)
        with open(self._file_log_path, 'w', encoding='utf-8') as file:
            json.dump(self._log, file, ensure_ascii=False, indent=4)

    def add_realty(self, realty: Realty, image: str) -> int:
        """Додає запис нерухомості в файл
        :param realty: Об'єкт нерухомості
        :param image: Посилання на зображення об'єкта
        """
        realty_info = {
            'id': len(self._data) + 1,
            'add_date': datetime.now().strftime('%Y/%m/%d/%H:%M'),
            'type': realty.get_type(),
            'area': realty.area,
            'rooms': realty.rooms,
            'address': realty.address,
            'owner': realty.owner,
            'cost': realty.cost,
            'status': 1,
            'image': image,
            'additional_info': {}
        }

        if isinstance(realty, Residential):
            realty_info['additional_info'].update({
                'kitchen_area': realty.kitchen_area,
                'rooms_area': realty.rooms_area,
                'renovation_status': realty.renovation_status
            })

            if isinstance(realty, Flat):
                realty_info['additional_info']['gallery'] = realty.gallery
            elif isinstance(realty, Mansion):
                realty_info['additional_info']['garden_size'] = realty.garden_size
            elif isinstance(realty, Apartment):
                realty_info['additional_info']['floors'] = realty.floors

        elif isinstance(realty, NonResidential):
            realty_info['additional_info']['purpose'] = realty.purpose

            if isinstance(realty, Storage):
                realty_info['additional_info']['fridge'] = realty.fridge
            elif isinstance(realty, Office):
                realty_info['additional_info']['floors'] = realty.floors

        self._data.append(realty_info)
        self._save_data()

        self._add_log(realty_info['id'], "Додано до файлу")
        return realty_info['id']

    def set_status(self, realty_id: int, status: int):
        """Міняє статус по ID."""
        for realty in self._data:
            if realty['id'] == realty_id:
                date = datetime.now().strftime('%Y/%m/%d/%H:%M')
                realty['status'] = status
                realty["sell_date"] = date
                self._save_data()
                self._add_log(realty_id, f"Зміна статусу об'єкта на {status}")
                break

    def get_full_base(self) -> list:
        """Повертає список всіх об'єктів у форматі dict, зі статусом: 1"""
        if os.path.exists(self._file_path):
            with open(self._file_path, 'r', encoding='utf-8') as file:
                content = file.read()
                data = json.loads(content) if content else []

            # Парсинг даних у потрібний формат
            full_base = []
            id_ = "N/A"
            for info in data:
                try:
                    id_ = int(info['id'])
                    realty_type = str(info['type'])
                    area = int(info['area'])
                    rooms = int(info['rooms'])
                    address = str(info['address'])
                    owner = str(info['owner'])
                    cost = int(info['cost'])
                    image = str(info['image'])
                    additional_info = info['additional_info']

                    if int(info['status']) == 1:
                        full_base.append(
                            (id_, realty_type, area, rooms, address, owner, cost, image, additional_info)
                        )

                except KeyError:
                    self._add_log(id_, "Помилка при зчитуванні ключа")
                    continue
                except ValueError:
                    self._add_log(id_, "Помилка: неправильний тип данних")
                    continue

            return full_base
        return []

    def parse_sold(self) -> list:
        """Повертає список проданих об'єктів у форматі (дата, ціна продажу)."""
        sold_items = []

        with open(self._file_path, 'r', encoding="UTF-8") as file:
            content = file.read()
            data = json.loads(content) if content else []

        for realty in data:
            if realty.get("status", -1) == 0:
                sold_items.append((realty.get("sell_date", "1/1/1000/12:00"), realty['cost']))

        return sold_items

    def check_address(self, address: str) -> bool:
        """Перевірка чи існує вже адреса в базі даних."""
        if not self._data:
            result = False
        else:
            result = any(realty['address'] == address for realty in self._data)
        return result

    def clear(self):
        self._data = []
        self._log = []
        self._load_log()

    def set_log_file(self, directory: str):
        self._file_log_path = directory
        self._load_log()

    def set_data_file(self, directory: str):
        self._file_path = directory
        self._load_data()

