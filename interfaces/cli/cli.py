from argparse import ArgumentParser
from Leilao.app.dao.dao_auction_json import DaoAuctionJson


class Cli:
    def __init__(self):
        self.dao_auction_json = DaoAuctionJson()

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
        self.dao_auction_json.save_winning_bid(self.args.joia,
                                               self.args.arrematante,
                                               self.args.preço,
                                               self.args.pagamento,
                                               self.args.data)

    def list_all_winning_bid(self):
        self.dao_auction_json.see_all_Winning_bid()

    def custom_search(self):
        winning_bid = self.dao_auction_json.search_winning_bid(self.args.arrematante)
        print(winning_bid)
