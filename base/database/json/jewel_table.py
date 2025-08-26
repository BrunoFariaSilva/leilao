import json
import os

from Leilao.base.database.json.table import Table


class JewelTable(Table):
    def __init__(self):
        super().__init__()

    def create_table_json(self):
        with open(self.table, "w", encoding="utf-8") as table:
            table.write(json.dumps([{"index": 0}]))

    def get_table_path(self):
        self.config_parser.read(os.path.join(os.path.dirname(__file__), "config_ini", "config.ini"))
        jewel_table = self.config_parser.get("paths", "jewel_table")

        return os.path.join(os.path.dirname(__file__), jewel_table)

    def write_in_table(self, dict_list: list):
        with open(self.table, "w") as table:
            table.write(json.dumps(dict_list, indent=5))

    def read_table(self) -> list[dict]:
        with open(self.table, "r") as table:
            dict_list = json.load(table)
        return dict_list
