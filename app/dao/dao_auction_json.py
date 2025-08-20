from datetime import datetime

from app.dao.dao_auction import DaoAuction
from base.database.database_json import DataBaseJson
from base.models.winning_bid import WinningBid


class DaoAuctionJson(DaoAuction):
    def __init__(self):
        super().__init__()
        self.database = DataBaseJson()

    def save_winning_bid(self, jewel, winner, price, payment, date_time):

        dictionary_wb = (self.auction.create_winning_bid
                         (jewel, winner, price, payment, date_time))

        wb_list = self.database.read_database()

        wb_list.append(dictionary_wb)
        self.database.write_in_base(wb_list)

        return dictionary_wb #retorno pra fins de teste

    def delete_winning_bid(self, winning_bid: WinningBid):
        db_list = self.database.read_database()
        dictionary_wb = winning_bid.convert_winning_bid_to_dictionary()

        for item in self.database.read_database():
            if item == dictionary_wb:
                db_list.remove(dictionary_wb)

        return self.database.write_in_base(db_list)

    def edit_winning_bid(self, winning_bid: WinningBid):
        wb_list = self.database.read_database()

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
                "payment": payment})

                break
        self.database.write_in_base(wb_list)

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
        dict_list = self.database.read_database()
        date_time = None

        for item in dict_list:
            if type(item.get("date_time")) is str:
                date_time = datetime.strptime(str(item.get("date_time")).replace('/', '').replace('-', '').replace('.', ''), "%d%m%y")

            bid = WinningBid(item.get("jewel"), item.get("winner"),
                            item.get("price"), item.get("payment"), date_time)
            wb_list.append(bid)

        return wb_list



                

