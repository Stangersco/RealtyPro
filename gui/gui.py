from kivy.app import App
from kivy.lang.builder import Builder
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.popup import Popup
from kivy.uix.button import Button
from kivy.uix.dropdown import DropDown
from kivy.properties import ListProperty

from classes import Flat, Mansion, Apartment
from classes import Shop
from database.dbAPI import DataBase

from .component import Log

# settings
Builder.load_file('gui/main.kv')
shop = Shop()
data_base = DataBase('database.db', 'realty', 'log')

REALTY_LIST = ['Flat', 'Mansion', 'Apartment']


class CreateClassPopupWindow(Popup):
    LABEL_INPUT_RATIO = ListProperty([0.25, 1])
    INPUT_LABEL_RATIO = ListProperty([0.75, 1])

    def __init__(self, **kwargs):
        super(CreateClassPopupWindow, self).__init__(**kwargs)
        self._dropdown = DropDown()
        self._renovation_status_dropdown = DropDown()

        # Add dropdown items
        for property_type in REALTY_LIST:
            btn = Button(text=property_type, size_hint_y=None, height=30)

            btn.bind(on_release=lambda button: self._select_property(button.text))
            self._dropdown.add_widget(btn)

        for property_type in ("new", "old"):
            btn = Button(text=property_type, size_hint_y=None, height=30)

            btn.bind(on_release=lambda button: self._select_renovation_property(button.text))
            self._renovation_status_dropdown.add_widget(btn)

    @property
    def dropdown(self):
        return self._dropdown

    @property
    def renovation_status_dropdown(self):
        return self._renovation_status_dropdown

    def _select_property(self, property_type):
        self.ids.dropdown_btn.text = property_type
        self._update_inputs(property_type)
        self._dropdown.dismiss()
        self._dropdown.clear_widgets()

        for property_ in REALTY_LIST:
            if property_ != property_type:
                btn = Button(text=property_, size_hint_y=None, height=30)

                btn.bind(on_release=lambda button: self._select_property(button.text))
                self._dropdown.add_widget(btn)

    def _select_renovation_property(self, property_type):
        self.ids.renovation_status_input.text = property_type
        self._renovation_status_dropdown.dismiss()
        self._renovation_status_dropdown.clear_widgets()

        for property_ in ("new", "old"):
            if property_ != property_type:
                btn = Button(text=property_, size_hint_y=None, height=30)
                btn.bind(on_release=lambda button: self._select_renovation_property(button.text))
                self._renovation_status_dropdown.add_widget(btn)

    def _update_inputs(self, property_type):
        """
        Оновлює поля введення на основі вибору типу приміщення.
        """
        inputs = self.ids
        if property_type == 'Flat':
            inputs.gallery_input.disabled = False
            inputs.garden_size_input.disabled = True
            inputs.floor_input.disabled = True
            inputs.renovation_status_input.disabled = True
        elif property_type == 'Mansion':
            inputs.gallery_input.disabled = True
            inputs.garden_size_input.disabled = False
            inputs.floor_input.disabled = True
        elif property_type == 'Apartment':
            inputs.gallery_input.disabled = True
            inputs.garden_size_input.disabled = True
            inputs.floor_input.disabled = False

    def create_property(self):
        """
        Створює приміщення на основі введених даних.
        """
        inputs = self.ids

        try:
            if inputs.dropdown_btn not in REALTY_LIST:
                print("ти там прихуїв")

            area = float(inputs.area_input.text)
            rooms = int(inputs.rooms_input.text)
            address = inputs.address_input.text
            owner = inputs.owner_input.text
            cost = float(inputs.cost_input.text)
            kitchen_area = float(inputs.kitchen_area_input.text)
            rooms_area = list(map(float, inputs.rooms_area_input.text.split()))
            renovation_status = inputs.renovation_status_input.text

            property_instance = None

            if inputs.property_spinner.text == 'Flat':
                gallery = inputs.gallery_input.text == 'Yes'
                property_instance = Flat(area, rooms, address, owner, cost, kitchen_area, rooms_area, renovation_status,
                                         gallery)
            elif inputs.property_spinner.text == 'Mansion':
                garden_size = float(inputs.garden_size_input.text)
                property_instance = Mansion(area, rooms, address, owner, cost, kitchen_area, rooms_area,
                                            renovation_status, garden_size)
            elif inputs.property_spinner.text == 'Apartment':
                floor = int(inputs.floor_input.text)
                property_instance = Apartment(area, rooms, address, owner, cost, kitchen_area, rooms_area,
                                              renovation_status, floor)

        except ValueError:
            print('value')
        else:
            print(type(property_instance))


class MainWindow(FloatLayout):
    def open_create_class_popup(self):
        CreateClassPopupWindow().open()


class RealtyPro(App):
    def build(self):
        return MainWindow()
