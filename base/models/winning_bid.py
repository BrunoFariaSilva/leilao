from datetime import datetime
from base.models.jewel import Jewel
from base.models.winner import Winner


class WinningBid:
    def __init__(self, jewel: Jewel, winner: Winner, price: float, payment: bool, data_time: datetime):

        self.jewel = jewel
        self.winner = winner
        self.price = price
        self.payment = payment
        self.data_time = data_time

    def convert_winning_bid_to_dictionary(self) -> dict:
        
        return {"winning_bid": self.get_actual_winning_bid(),
                "winner": self.winner,
                "jewel": self.jewel,
                "price": self.price,
                "payment": self.payment,
                "date_time": self.data_time}

    def get_last_winning_bid(self) -> int:
        from base.database.database_json import DataBaseJson
        from operator import itemgetter
        database = DataBaseJson().read_database()
        last_winning_bid_index = max(database, key=itemgetter("auction"))["auction"] + 1
        print(f'DEBUG Last_winning_big: {last_winning_bid_index}')
        return last_winning_bid_index
        pass

    def get_actual_winning_bid(self) -> int:
        auction_index = self.get_last_winning_bid()
        return auction_index
    
