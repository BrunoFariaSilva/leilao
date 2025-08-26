from datetime import datetime
from operator import itemgetter
from Leilao.base.database.json.winning_bid_table_json import WinningBidTable
from Leilao.base.models.jewel import Jewel
from Leilao.base.models.winner import Winner


class WinningBid:
    def __init__(self, jewel: Jewel, winner: Winner, price: float, payment: bool, data_time: datetime):
        self.index = self.set_new_index()
        self.jewel = jewel
        self.winner = winner
        self.price = price
        self.payment = payment
        self.data_time = data_time

    def convert_winning_bid_to_dictionary(self) -> dict:
        return {"index": self.index,
                "winner": self.winner,
                "jewel": self.jewel,
                "price": self.price,
                "payment": self.payment,
                "date_time": self.data_time}


    def get_last_index(self)-> int:
        winning_bid_list = WinningBidTable().read_table()
        last_index = max(winning_bid_list,  key= itemgetter("index"))["index"]
        return last_index

    def set_new_index(self)-> int:
        return self.get_last_index() + 1