from datetime import datetime
from Leilao.base.database.json.winning_bid_table_json import WinningBidTable
from Leilao.base.models.winning_bid import WinningBid


class DaoWinningBid:
    def __init__(self):

        self.database = WinningBidTable()

    def save_winning_bid(self, dictionary_wb):
        wb_list = self.database.read_table()

        wb_list.append(dictionary_wb)
        self.database.write_in_table(wb_list)

        return dictionary_wb #retorno pra fins de teste

    def delete_winning_bid(self, winning_bid: WinningBid):
        db_list = self.database.read_table()
        dictionary_wb = winning_bid.convert_winning_bid_to_dictionary()

        for item in self.database.read_table():
            if item == dictionary_wb:
                db_list.remove(dictionary_wb)

        return self.database.write_in_table(db_list)

    def edit_winning_bid(self, winning_bid: WinningBid):
        wb_list = self.database.read_table()

        for dictionary in wb_list:
            if winning_bid.convert_winning_bid_to_dictionary() in dictionary:

                jewel = input("JOIA: ")
                winner = input("ARREMATANTE: ")
                price = input("VALOR: ")
                payment = input("PAYMENT: ")
                date_time = input("DATA: ")

                dictionary.update({"winner": winner,
                "jewel": jewel,
                "price": price,
                "payment": payment}),

                break
        self.database.write_in_table(wb_list)

    def see_all_Winning_bid(self):
        wb_list = self._dictionarys_to_bids()
        for item in wb_list:
            print(item.winner, item.jewel, item.price, item.payment, item.data_time)

    def search_winning_bid(self, winner):
        wb_list = self._dictionarys_to_bids()

        for item in wb_list:
            if winner == item.winner:
                return [item.winner, item.jewel, item.price, item.payment, item.data_time]

        return f"{winner} não foi encontrado."

    def _dictionarys_to_bids(self) -> list[WinningBid]:
        wb_list = []
        dict_list = self.database.read_table()
        date_time = None

        for item in dict_list:
            if type(item.get("date_time")) == str:
                date_time = datetime.strptime(item.get("date_time"), "%d%m%y")

            bid = WinningBid(item.get("jewel"), item.get("winner"),
                             item.get("price"), item.get("payment"), date_time)
            wb_list.append(bid)

        return wb_list



                

