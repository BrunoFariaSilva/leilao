from Leilao.base.database.database_json import DataBaseJson
from Leilao.base.models.auction import Auction
from Leilao.base.models.winning_bid import WinningBid


class DaoAuction:
    def __init__(self):
        self.auction = Auction()

    def save_winning_bid(self, jewel, winner, price,payment, date_time):
        pass

    def delete_winning_bid(self, winning_bid: WinningBid):
       pass

    def edit_winning_bid(self, winning_bid: WinningBid):
        pass

    def see_all_Winning_bid(self):
        pass

    def search_winning_bid(self, winner):
        pass