from Leilao.base.database.json.jewel_table import JewelTable


class DaoJewel:
    def __init__(self):
        self.jewel_table = JewelTable()


    def save(self, jewel_dict: dict):
        jewel_list = self.jewel_table.read_table()
        jewel_list.append(jewel_dict)

        self.jewel_table.write_in_table(jewel_list)



