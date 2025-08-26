import json
import os
from configparser import ConfigParser
from pathlib import Path

class Table:
    def __init__(self):
        self.config_parser = ConfigParser()
        self.table = Path(self.get_table_path())

        if not self.table.exists():
            self.create_table_json()

    def create_table_json(self):
        pass

    def get_table_path(self):
       pass

    def write_in_table(self, dict_list: list):
        pass

    def read_table(self) -> list[dict]:
        pass
