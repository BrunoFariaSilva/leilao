from argparse import ArgumentParser

from Leilao.app.dao.dao_jewel import DaoJewel
from Leilao.app.dao.dao_winning_bid import DaoWinningBid
from Leilao.base.models.jewel import Jewel
from Leilao.base.models.winning_bid import WinningBid


class Cli:
    def __init__(self):
        self.dao_winning_bid = DaoWinningBid()
        self.dao_jewel = DaoJewel()

        argument_parser = ArgumentParser()
        self.subparser = argument_parser.add_subparsers(dest= "command")

        self.save_parser = self.subparser.add_parser("novo")
        self.save_parser.add_argument("--joia")
        self.save_parser.add_argument("--arrematante")
        self.save_parser.add_argument("--preço")
        self.save_parser.add_argument("--pagamento")
        self.save_parser.add_argument("--data")

        self. see_parser = self.subparser.add_parser("ver")

        self.search_parser = self.subparser.add_parser("buscar")
        self.search_parser.add_argument("--arrematante")

        self.args = argument_parser.parse_args()

    def add_winning_bid(self):
        bid = WinningBid(self.args.joia,self.args.arrematante, self.args.preço,
                         self.args.pagamento, self.args.data)

        self.dao_winning_bid.save_winning_bid(bid.convert_winning_bid_to_dictionary())

        jewel = Jewel(self.args.joia, bid.index)
        self.dao_jewel.save(jewel.convert_jewel_to_dict())

        print("Arremate salvo no banco.")

    def list_all_winning_bid(self):
        self.dao_winning_bid.see_all_Winning_bid()

    def custom_search(self):
        winning_bid = self.dao_winning_bid.search_winning_bid(self.args.arrematante)
        print(winning_bid)
