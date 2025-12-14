import json
from datetime import datetime
from os import listdir
from random import choice

from kivy import Config
from kivy.app import App
from kivy.core.window import Window
from kivy.lang.builder import Builder
from kivy.properties import ListProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.dropdown import DropDown
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.popup import Popup

from classes import Flat, Mansion, Apartment, Office, Storage
from classes import Shop
from classes.realty import Realty
from database.dbAPI import DataBase
from globals import TRANSLATE_REALTY_SELECT_TYPE, TRANSLATE_SORT, TRANSLATE_REALTY_LIST
from .component import (FlatLayout, MansionLayout,
                        ApartmentLayout, OfficeLayout, StorageLayout, FlatInfoLayout, MansionInfoLayout,
                        ApartmentInfoLayout, StorageInfoLayout, OfficeInfoLayout)

# змінні
shop = Shop()  # екземпляр класу магазин
data_base = DataBase('database/main.txt', "database/log.txt")

# settings
Builder.load_file('gui/main.kv')
Builder.load_file('gui/component.kv')

Config.set('input', 'mouse', 'mouse,disable_multitouch')


class MessagePopup(Popup):
    """
    Клас який є вспливаючим вікном з інформацією
    """

    def __init__(self, text="", button_text="", size_hint=None, **kwargs):
        """
        :param text: Текст сповіщення
        :param button_text: Текст кнопки
        """
        super().__init__()
        if size_hint is not None:
            self.size_hint=size_hint
        self.ids.message.text = text
        if button_text:
            self.ids.button.text = button_text


class SelectPeriodLabel(Popup):
    def get_earn(self):
        try:
            date1_str = self.ids.date1.text
            date2_str = self.ids.date2.text

            date1 = datetime.strptime(date1_str, '%d.%m.%Y')
            date2 = datetime.strptime(date2_str, '%d.%m.%Y')

            list_sold = data_base.parse_sold()

            total_sum = 0
            for sold_item in list_sold:
                sold_date_str, value = sold_item
                sold_date = datetime.strptime(sold_date_str, '%Y/%m/%d/%H:%M')

                # Если дата продажи в диапазоне, добавляем сумму
                if date1 <= sold_date <= date2:
                    total_sum += value

            MessagePopup(f"Загальний заробіток за {date1_str} - {date2_str}\nстановить: {total_sum}").open()
        except ValueError:
            MessagePopup(f"Некоректно введена дата").open()


class LoadFile(Popup):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._path_file = self._load_func = None

    def _on_file_drop(self, window, file_path):
        self.ids.button.disabled = True

        file_path = file_path.decode('utf-8')

        self._path_file = file_path
        self.ids.text_input.text = file_path

        problem_id = []
        data = []

        # перевірчка чи файл є json
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                content = file.read()
                if content:
                    data = json.loads(content)
                else:
                    MessagePopup("Файл пустий").open()

        except json.decoder.JSONDecodeError:
            MessagePopup("Неправильний формат файлу").open()
            return

        id_ = None

        # перевіряємо всі елементи в файлі на валідність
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
                status = int(info['status'])

                realty = None

                if realty_type == "Flat":
                    kitchen_area = additional_info.get('kitchen_area')
                    rooms_area = additional_info.get('rooms_area')
                    renovation_status = additional_info.get('renovation_status')
                    gallery = additional_info.get('gallery')

                    if None in [kitchen_area, rooms_area, renovation_status, gallery]:
                        problem_id.append(
                            {"id": id_, "problem": "Неправильний або відсутній ключ додаткових параметрів"})
                        continue

                elif realty_type == "Mansion":
                    kitchen_area = additional_info.get('kitchen_area')
                    rooms_area = additional_info.get('rooms_area')
                    renovation_status = additional_info.get('renovation_status')
                    garden_size = additional_info.get('garden_size')

                    if None in [kitchen_area, rooms_area, renovation_status, garden_size]:
                        problem_id.append(
                            {"id": id_, "problem": "Неправильний або відсутній ключ додаткових параметрів"})
                        continue

                elif realty_type == "Apartment":
                    kitchen_area = additional_info.get('kitchen_area')
                    rooms_area = additional_info.get('rooms_area')
                    renovation_status = additional_info.get('renovation_status')
                    floors = additional_info.get('floors')

                    if None in [kitchen_area, rooms_area, renovation_status, floors]:
                        problem_id.append(
                            {"id": id_, "problem": "Неправильний або відсутній ключ додаткових параметрів"})
                        continue

                    # Non-residential properties
                elif realty_type == "Storage":
                    purpose = additional_info.get('purpose')
                    fridge = additional_info.get('fridge')

                    if purpose is None or fridge is None:
                        problem_id.append(
                            {"id": id_, "problem": "Неправильний або відсутній ключ додаткових параметрів"})
                        continue

                elif realty_type == "Office":
                    purpose = additional_info.get('purpose')
                    floors = additional_info.get('floors')

                    if purpose is None or floors is None:
                        problem_id.append(
                            {"id": id_, "problem": "Неправильний або відсутній ключ додаткових параметрів"})
                        continue

                else:
                    problem_id.append({"id": id_, "problem": f"Непідтримуємий тип нерухамості: {realty_type}"})

            except KeyError:
                problem_id.append({"id": id_ if id_ else "N/A", "problem": "Неправильний або відсутній ключ"})
                continue

            except ValueError:
                problem_id.append({"id": id_, "problem": "Неправильний тип даних"})
                continue

        print(problem_id)
        MessagePopup('\n'.join([str(x) for x in problem_id]), size_hint=(0.7, 0.7)).open() if problem_id else None
        self.ids.button.disabled = False

    def _load_file(self):
        # виконується при натисненні кнопки загрузити
        if self._path_file is None:
            return
        self.ids.button.disabled = False
        shop.clear()
        data_base.clear()
        data_base.set_data_file(self._path_file)

        main_window.load()
        main_window.reload()

        self.dismiss()

    def open(self):
        super().open()
        Window.bind(on_dropfile=self._on_file_drop)

    def dismiss(self, *_args, **kwargs):
        super().dismiss(*_args, **kwargs)
        Window.unbind(on_dropfile=self._on_file_drop)


class CreateClassPopupWindow(Popup):
    LABEL_INPUT_RATIO = ListProperty([0.35, None])
    INPUT_LABEL_RATIO = ListProperty([0.55, None])

    def __init__(self, **kwargs):
        super(CreateClassPopupWindow, self).__init__(**kwargs)
        self._realty_type = None
        self._layout = None

    def _update_inputs(self):
        """
        Оновлює поля введення на основі вибору типу приміщення.
        """
        # ('Flat', 'Mansion', 'Apartment', 'Office', 'Storage')
        directory = f'images/{self._realty_type}'
        image = listdir(directory)
        self.ids.image_input.source = f'{directory}/{choice(image)}'

        match self._realty_type:
            case "Flat":
                self._layout = FlatLayout()
                self.ids.other_settings.add_widget(self._layout, 1)
            case "Mansion":
                self._layout = MansionLayout()
                self.ids.other_settings.add_widget(self._layout, 1)
            case "Apartment":
                self._layout = ApartmentLayout()
                self.ids.other_settings.add_widget(self._layout, 1)
            case "Office":
                self._layout = OfficeLayout()
                self.ids.other_settings.add_widget(self._layout, 1)
            case "Storage":
                self._layout = StorageLayout()
                self.ids.other_settings.add_widget(self._layout, 1)

    def create_property(self):
        """
        Створює екземпляр приміщення на основі введених даних.
        """
        inputs = self.ids
        realty_instance = None

        # Валідація
        try:
            area = int(inputs.area_input.text)
            rooms = int(inputs.rooms_input.text)
            address = inputs.address_input.text
            owner = inputs.owner_input.text
            cost = int(inputs.cost_input.text)

            if data_base.check_address(address):
                MessagePopup("На дану адресу вже зареєстрована нерухомість", "Продовжити").open()
                return

            elif area < 1:
                MessagePopup("Некоректна проща", "Продовжити").open()
                return

            elif rooms < 1:
                MessagePopup("Некоректне значення кімнат", "Продовжити").open()
                return

            elif cost < 1:
                MessagePopup("Некоректна ціна", "Продовжити").open()
                return

        except ValueError:
            MessagePopup("Некоректно введені дані", "Продовжити").open()
            return

        inputs = self._layout.ids

        if self._realty_type in ("Flat", "Mansion", "Apartment"):
            kitchen_area = int(self._layout.ids.kitchen_area_input.text)
            rooms_area = list(map(int, self._layout.ids.rooms_area_input.text.split()))
            renovation_status = self._layout.ids.renovation_status_input.text

            # Помилка якщо кількість площ для кімнат не співпадає кількістю кімнат, або їх сума бульза за загальну
            if sum(rooms_area) + kitchen_area > area:
                MessagePopup("Некоректні значення площ", "Продовжити").open()
                return

            if len(rooms_area) != rooms:
                MessagePopup("Кількість описаних площ кімнат нерівна кількості кімнат", "Продовжити").open()
                return

            elif self._realty_type == "Flat":
                gallery = inputs.gallery_input.active
                realty_instance = Flat(area, rooms, address, owner, cost,
                                       kitchen_area, rooms_area, renovation_status, gallery)

            elif self._realty_type == "Mansion":
                garden_size = inputs.garden_size_input.text
                realty_instance = Mansion(area, rooms, address, owner, cost,
                                          kitchen_area, rooms_area, renovation_status, garden_size)

            elif self._realty_type == "Apartment":
                floors = inputs.floors_input.text
                realty_instance = Apartment(area, rooms, address, owner, cost,
                                            kitchen_area, rooms_area, renovation_status, floors)

        else:
            purpose = inputs.purpose.text
            if self._realty_type == "Office":
                floors = int(inputs.floors_input.text)
                realty_instance = Office(area, rooms, address, owner, cost, purpose, floors)
            elif self._realty_type == "Storage":
                fridge = int(inputs.fridge_input.text)
                realty_instance = Storage(area, rooms, address, owner, cost, purpose, fridge)

        self.dismiss()

        # створення екземпляра класу і заповнення таблиці з данними
        if realty_instance:
            image = self.ids.image_input.source

            key = data_base.add_realty(realty_instance, image)
            log = Log(key, realty_instance, image)
            shop.add_realty(key, realty_instance, image)

            main_window.ids.scroll_layout.add_widget(log)

            MessagePopup("Успішно добавлено", "Продовжити")
            self.dismiss()

    def open(self, realty_type: str, *args, **kwargs):
        self.title = f"Додати {realty_type}"
        self._realty_type = TRANSLATE_REALTY_LIST.get(realty_type, "")
        self._update_inputs()

        super().open(*args, **kwargs)


class ViewInfoPopup(Popup):
    """
    Вспливаюче вікно з ігформацією про квартиру
    """
    LABEL_INPUT_RATIO = ListProperty([0.45, None])
    INPUT_LABEL_RATIO = ListProperty([0.55, None])

    def __init__(self, id_: int, realty: (Flat, Mansion, Apartment, Storage, Office),
                 image_source: str, **kwargs):
        super().__init__(**kwargs)

        translate_type = dict(zip(TRANSLATE_REALTY_LIST.values(), TRANSLATE_REALTY_SELECT_TYPE.keys())).get(
            realty.get_type(),
            "N/A")
        self.title = f"{translate_type}"

        self._image_source = image_source
        self._id = id_
        self._realty = realty

        if not isinstance(self._realty, (Flat, Mansion, Apartment, Storage, Office)):
            MessagePopup("Data error").open()
            return

        inputs = self._set_inputs()

        if isinstance(realty, Flat):
            layout = FlatInfoLayout()

            layout.ids.kitchen_area_input.text = str(realty.kitchen_area)
            layout.ids.rooms_area_input.text = str(realty.rooms_area)
            layout.ids.renovation_status_input.text = str(realty.renovation_status)
            layout.ids.gallery_input.text = str(bool(int(realty.gallery)))

        elif isinstance(realty, Mansion):
            layout = MansionInfoLayout()

            layout.ids.kitchen_area_input.text = str(realty.kitchen_area)
            layout.ids.rooms_area_input.text = str(realty.rooms_area)
            layout.ids.renovation_status_input.text = str(realty.renovation_status)
            layout.ids.garden_size_input.text = str(realty.garden_size)

        elif isinstance(realty, Apartment):
            layout = ApartmentInfoLayout()

            layout.ids.kitchen_area_input.text = str(realty.kitchen_area)
            layout.ids.rooms_area_input.text = str(realty.rooms_area)
            layout.ids.renovation_status_input.text = str(realty.renovation_status)
            layout.ids.floors_input.text = str(realty.floors)

        elif isinstance(realty, Storage):
            layout = StorageInfoLayout()

            layout.ids.purpose.text = str(realty.purpose)
            layout.ids.fridge_input.text = str(realty.fridge)

        else:
            # Office
            layout = OfficeInfoLayout()

            layout.ids.purpose.text = str(realty.purpose)
            layout.ids.floors_input.text = str(realty.floors)

        inputs.other_settings.add_widget(layout, 1)

    def _set_inputs(self):
        inputs = self.ids
        inputs.area_input.text = str(self._realty.area)
        inputs.rooms_input.text = str(self._realty.rooms)
        inputs.address_input.text = str(self._realty.address)
        inputs.owner_input.text = str(self._realty.owner)
        inputs.cost_input.text = str(self._realty.cost)

        inputs.image_input.source = self._image_source

        return inputs

    def _change_to_sold(self):
        """
        Видаляє обєкт з магазину
        Змінює статус в базі данних на 0
        Перезагрузка таблиці
        """
        self.dismiss()
        shop.remove_realty(self._realty)
        data_base.set_status(self._id, 0)
        main_window.reload()

        MessagePopup("Успішно").open()


class Log(BoxLayout):
    def __init__(self, key: int, realty: Realty, image_source: str, **kwargs):
        super().__init__(**kwargs)

        self._key = key
        self._realty = realty
        self._view_popup = ViewInfoPopup(self._key, realty, image_source)
        inputs = self.ids

        inputs.image.source = image_source

        translate = dict(zip(TRANSLATE_REALTY_LIST.values(), TRANSLATE_REALTY_LIST.keys()))
        inputs.type.ids.key.text = 'Нерухомість:'
        inputs.type.ids.value.text = translate.get(realty.get_type(), "Error")

        inputs.area.ids.key.text = 'Площа:'
        inputs.area.ids.value.text = str(self._realty.area)

        inputs.rooms.ids.key.text = 'Кімнати:'
        inputs.rooms.ids.value.text = str(self._realty.rooms)

        inputs.address.ids.key.text = 'Адреса:'
        inputs.address.ids.value.text = str(self._realty.address)

        inputs.owner.ids.key.text = 'Власник:'
        inputs.owner.ids.value.text = str(self._realty.owner)

        inputs.cost.ids.key.text = 'Ціна:'
        inputs.cost.ids.value.text = str(self._realty.cost)

    def show(self):
        self._view_popup.open()


class ContextMenu(BoxLayout):

    def add_widget(self, widget, *args, **kwargs):
        super().add_widget(widget, *args, **kwargs)
        self.size[1] += widget.height


class MainWindow(FloatLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self._dropdown_add = DropDown()
        self._dropdown_select_sort = DropDown()
        self._dropdown_select_search = DropDown()

        self._dropdown_more = DropDown()

        self._context_menu = ContextMenu()

        self.load()

        for realty in TRANSLATE_REALTY_LIST:
            self._dropdown_add.add_widget(Button(text=realty, size_hint_y=None, height=30, on_release=
            lambda button: CreateClassPopupWindow().open(button.text)))

        for key in TRANSLATE_SORT.keys():
            self._dropdown_select_sort.add_widget(Button(text=key, size_hint_y=None, height=30, on_release=
            lambda button: self._sort(button.text)))

        for key in TRANSLATE_REALTY_SELECT_TYPE.keys():
            if key != "Всі":
                self._dropdown_select_search.add_widget(Button(text=key, size_hint_y=None, height=30, on_release=
                lambda button: self._set_text_type_search_button(button.text)))

        self._dropdown_more.add_widget(Button(text="Власники з більше\n 2 об'єктами", size_hint_y=None, height=60,
                                              on_release=lambda x: (shop.search_count_realty_owner(), self.reload())))
        self._dropdown_more.add_widget(Button(text="Найдорожча нерухомість", size_hint_y=None, height=30,
                                              on_release=lambda x: (shop.get_the_most_expensive(), self.reload())))
        self._dropdown_more.add_widget(Button(text="Найдешевша нерухомість", size_hint_y=None, height=30,
                                              on_release=lambda x: (shop.get_the_cheapest(), self.reload())))
        self._dropdown_more.add_widget(Button(text="Найбільша нерухомість", size_hint_y=None, height=30,
                                              on_release=lambda x: (shop.get_the_largest(), self.reload())))
        self._dropdown_more.add_widget(Button(text="Найменша нерухомість", size_hint_y=None, height=30,
                                              on_release=lambda x: (shop.get_the_smallest(), self.reload())))
        self._dropdown_more.add_widget(Button(text="Підрахувати прибуток", size_hint_y=None, height=30,
                                              on_release=lambda x: SelectPeriodLabel().open()))
        self._dropdown_more.add_widget(Button(text="Загрузити базу", size_hint_y=None, height=30,
                                              on_release=lambda x: LoadFile().open()))

        self._context_menu.add_widget(Button(text="Підрахувати прибуток", size_hint_y=None, height=30,
                                             on_release=lambda x: SelectPeriodLabel().open()))
        self._context_menu.add_widget(Button(text="Загрузити базу", size_hint_y=None, height=30,
                                             on_release=lambda x: LoadFile().open()))
        self._context_menu.add_widget(Button(text="Обновити", size_hint_y=None, height=30,
                                             on_release=lambda x: (shop.search(dict()), self.reload())))

    def on_touch_down(self, touch):
        """
        Реалізація відображення контекстного меню
        :param touch: Натиснення кнопки
        """
        super(MainWindow, self).on_touch_down(touch)
        if touch.button == 'right':
            size = Window.size
            self._context_menu.pos = touch.pos
            if size[1] - self._context_menu.pos[1] < self._context_menu.size[1]:
                self._context_menu.pos[1] -= (self._context_menu.size[1])
            if size[0] - self._context_menu.pos[0] < self._context_menu.size[0]:
                self._context_menu.pos[0] -= self._context_menu.size[0]

            if self._context_menu not in self.ids.front_float_layout.children:
                self.ids.front_float_layout.add_widget(self._context_menu)

        else:
            if self._context_menu in self.ids.front_float_layout.children:
                self.ids.front_float_layout.remove_widget(self._context_menu)

    def load(self):
        """
        Загрузка з бази данних в магазин і відображення
        """
        data = data_base.get_full_base()
        if not data:
            return
        for info in data:
            id_, realty_type, area, rooms, address, owner, cost, image, additional_info = info

            realty = None
            # get

            # Для житлових
            if realty_type == "Flat":
                kitchen_area = additional_info['kitchen_area']
                rooms_area = (additional_info['rooms_area'])
                renovation_status = additional_info['renovation_status']
                gallery = bool(additional_info['gallery'])
                realty = Flat(area, rooms, address, owner, cost, kitchen_area, rooms_area, renovation_status, gallery)
            elif realty_type == "Mansion":
                kitchen_area = additional_info['kitchen_area']
                rooms_area = (additional_info['rooms_area'])
                renovation_status = additional_info['renovation_status']
                garden_size = additional_info['garden_size']
                realty = Mansion(area, rooms, address, owner, cost, kitchen_area,
                                 rooms_area, renovation_status, garden_size)
            elif realty_type == "Apartment":
                kitchen_area = additional_info['kitchen_area']
                rooms_area = (additional_info['rooms_area'])
                renovation_status = additional_info['renovation_status']
                floors = additional_info['floors']
                realty = Apartment(area, rooms, address, owner, cost, kitchen_area,
                                   rooms_area, renovation_status, floors)

            # Для нежитлових
            elif realty_type == "Storage":
                purpose = additional_info['purpose']
                fridge = additional_info['fridge']
                realty = Storage(area, rooms, address, owner, cost, purpose, fridge)
            elif realty_type == "Office":
                purpose = additional_info['purpose']
                floors = additional_info['floors']
                realty = Office(area, rooms, address, owner, cost, purpose, floors)

            # основна дія для загрузки
            if realty:
                shop.add_realty(id_, realty, image)
                log = Log(id_, realty, image)

                self.ids.scroll_layout.add_widget(log, 0)

    def reload(self):
        """
        Виконує перезагрузку таблиці з інформацією
        """
        self.ids.scroll_layout.clear_widgets()
        for realty_info in shop.realty:
            key = realty_info["id"]
            realty = realty_info["realty"]
            image = realty_info["image"]

            log = Log(key, realty, image)

            self.ids.scroll_layout.add_widget(log, 0)

    def _sort(self, dont_translate_key: str):
        """
        Виконуємо сортування елементів в таблиці за ключем
        :param dont_translate_key: ключ по якому ми сортуємо приймаємо мовою інтерфесу
        :return: None
        """
        self._dropdown_select_sort.dismiss()

        key = TRANSLATE_SORT.get(dont_translate_key, 'date')
        shop.sort(key, self.ids.reverse_check_box.active)

        self.ids.sort_button.text = dont_translate_key

        self.reload()

    def search(self):
        """
        Шукаємо в нашому магазині об'єкти які відповідають запитам
        :return: None
        """
        d = dict()
        inputs = self.ids
        d['type'] = TRANSLATE_REALTY_SELECT_TYPE[inputs.realty_type_input.text]

        d['area'] = inputs.area_input.text if inputs.area_input.text else None
        d['rooms'] = inputs.rooms_input.text if inputs.rooms_input.text else None
        d['address'] = inputs.address_input.text if inputs.address_input.text else None
        d['owner'] = inputs.owner_input.text if inputs.owner_input.text else None
        d['cost'] = inputs.cost_input.text if inputs.cost_input.text else None
        shop.search(d)
        self.reload()

    def _set_text_type_search_button(self, text: str):
        """
        :param text: мінємо текст кнопки для вибору типу нерухомості яку ми шукаємо
        :return:
        """
        self.ids.realty_type_input.text = text
        self._dropdown_select_search.dismiss()
        self._dropdown_select_search.clear_widgets()

        for key in TRANSLATE_REALTY_SELECT_TYPE.keys():
            if key != text:
                self._dropdown_select_search.add_widget(Button(text=key, size_hint_y=None, height=30, on_release=
                lambda button: self._set_text_type_search_button(button.text)))

    @property
    def dropdown_add(self):
        return self._dropdown_add

    @property
    def dropdown_select_sort(self):
        return self._dropdown_select_sort

    @property
    def dropdown_select_search(self):
        return self._dropdown_select_search

    @property
    def dropdown_more(self):
        return self._dropdown_more


main_window = MainWindow()


class RealtyPro(App):
    icon = 'icon.ico'

    def build(self):
        return main_window
