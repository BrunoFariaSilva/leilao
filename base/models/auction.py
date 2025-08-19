from datetime import datetime
from Leilao.base.models.winning_bid import WinningBid


class Auction:
    def __init__(self):
        self.datetime = datetime.now()

    def create_winning_bid(self, jewel, winner, price,
                           payment,date_time):
        new_winning_bid = WinningBid(jewel, winner,
                                     price, payment, date_time)

        return new_winning_bid.convert_winning_bid_to_dictionary()

    def _soma_total_adquirido(self):
        pass

    def ver_devedores(self):
        pass