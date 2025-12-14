from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.dropdown import DropDown
from kivy.uix.gridlayout import GridLayout

from globals import RENOVATION_STATUS


class ScrollLayout(GridLayout):
    pass


class InformationBlock(BoxLayout):
    pass


class ResidentialLabel(GridLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self._renovation_status_dropdown = DropDown()

        for property_type in RENOVATION_STATUS:
            btn = Button(text=property_type, size_hint_y=None, height=30)

            btn.bind(on_release=lambda button: self._select_renovation_property(button.text))
            self._renovation_status_dropdown.add_widget(btn)

        self.ids.renovation_status_input.text = RENOVATION_STATUS[0]

    @property
    def renovation_status_dropdown(self):
        return self._renovation_status_dropdown

    def _select_renovation_property(self, property_type):
        self.ids.renovation_status_input.text = property_type
        self._renovation_status_dropdown.dismiss()
        self._renovation_status_dropdown.clear_widgets()

        for property_ in RENOVATION_STATUS:
            if property_ != property_type:
                btn = Button(text=property_, size_hint_y=None, height=30)
                btn.bind(on_release=lambda button: self._select_renovation_property(button.text))
                self._renovation_status_dropdown.add_widget(btn)


class NonResidentialLabel(BoxLayout):
    pass


class FlatLayout(ResidentialLabel):
    pass


class MansionLayout(ResidentialLabel):
    pass


class ApartmentLayout(ResidentialLabel):
    pass


class OfficeLayout(NonResidentialLabel):
    pass


class StorageLayout(NonResidentialLabel):
    pass


class ResidentialInfoLabel(GridLayout):
    # компоненти для відображення інформації про клас
    pass


class NonResidentialInfoLabel(BoxLayout):
    pass


class FlatInfoLayout(ResidentialInfoLabel):
    pass


class MansionInfoLayout(ResidentialInfoLabel):
    pass


class ApartmentInfoLayout(ResidentialInfoLabel):
    pass


class OfficeInfoLayout(NonResidentialInfoLabel):
    pass


class StorageInfoLayout(NonResidentialInfoLabel):
    pass
