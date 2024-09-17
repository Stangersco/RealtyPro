from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout


class ScrollLayout(GridLayout):
    pass


class InformationBlock(BoxLayout):
    pass


class Log(BoxLayout):
    def __init__(self, realty=1, index=0, **kwargs):
        super().__init__(**kwargs)

        self._index = index
        self._realty = realty

    @property
    def index(self):
        return self._index


