from sqlite3 import connect


class DataBase:
    def __init__(self, data_base, table_realty, table_log):
        self.table_log = table_log
        self.table_realty = table_realty
        self._data_base = data_base


        


