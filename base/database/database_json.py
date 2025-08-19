import json
import os
from configparser import ConfigParser
from pathlib import Path


class DataBaseJson:
    def __init__(self):
        self.config_parser = ConfigParser()
        self.database = Path(self.get_database_path())

        if not self.database.exists():
            self.create_database_json()


    def create_database_json(self):
        dictionary = [{"": ""}]
        with open(self.database, 'w', encoding= "utf-8") as db:
            db.write(json.dumps(dictionary))

    def get_database_path(self):
        self.config_parser.read(os.path.join(os.path.dirname(__file__), "config_ini", "config.ini"))
        database = self.config_parser.get("paths", "db_json")

        return os.path.join(os.path.dirname(__file__), database)

    def write_in_base(self, dict_list: list):
        with open(self.database, "w", encoding="utf-8") as db:
            db.write(json.dumps(dict_list, indent= 5))

    def read_database(self) -> list[dict]:
        with open(self.database, "r") as db:
            data_list = json.load(db)

        return data_list
