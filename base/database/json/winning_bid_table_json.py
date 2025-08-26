import json
import os
from Leilao.base.database.json.table import Table


class WinningBidTable(Table):
    def __init__(self):
       super().__init__()


    def create_table_json(self):
        dictionary = [{"index": 0}]
        with open(self.table, 'w', encoding= "utf-8") as db:
            db.write(json.dumps(dictionary))

    def get_table_path(self):
        self.config_parser.read(os.path.join(os.path.dirname(__file__), "config_ini", "config.ini"))
        database = self.config_parser.get("paths", "db_json")

        return os.path.join(os.path.dirname(__file__), database)

    def write_in_table(self, dict_list: list):
        with open(self.table, "w", encoding="utf-8") as db:
            db.write(json.dumps(dict_list, indent= 5))

    def read_table(self) -> list[dict]:
        with open(self.table, "r") as db:
            data_list = json.load(db)

        return data_list
