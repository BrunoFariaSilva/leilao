from datetime import datetime
from Leilao.base.models.jewel import Jewel
from Leilao.base.models.winner import Winner


class WinningBid:
    def __init__(self, jewel: Jewel, winner: Winner, price: float, payment: bool, data_time: datetime):

        self.jewel = jewel
        self.winner = winner
        self.price = price
        self.payment = payment
        self.data_time = data_time

    def convert_winning_bid_to_dictionary(self) -> dict:
        return {"winner": self.winner,
                "jewel": self.jewel,
                "price": self.price,
                "payment": self.payment,
                "date_time": self.data_time}

