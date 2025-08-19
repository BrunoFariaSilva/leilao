from Leilao.app.dao.dao_auction import DaoAuction
from Leilao.app.dao.dao_auction_json import DaoAuctionJson
from Leilao.base.database.database_json import DataBaseJson
from Leilao.base.models.winning_bid import WinningBid


def test_save_winning_bid():
    dao_auction_json = DaoAuctionJson()
    db = DataBaseJson()

    #date = datetime(2025,8,14)

    wb = dao_auction_json.save_winning_bid("bolo",
                                 "Antao",
                                 20.0,
                                 True)

    list_db = db.read_database()

    assert wb in list_db
        
def test_delete_winning_bid():
    dao_auction_json = DaoAuctionJson()
    db = DataBaseJson()
    wb = WinningBid("bolo","Antao",20.0,True)

    dao_auction_json.delete_winning_bid(wb)

    assert  wb.convert_winning_bid_to_dictionary() not in db.read_database()

# def test_edit_winning_bid():
#     dao_auction_json = DaoAuctionJson()
#     db = DataBaseJson()
#
#     wb = dao_auction_json.save_winning_bid("bolo", "Antao", 20.0, True)
#
#     dao_auction_json.edit_winning_bid(wb)
#     new_wb = WinningBid("assado","francisco",20.0,False)
#
#     assert new_wb in db.read_database()

def test_see_all_Winning_bid():
    dao_auction_json = DaoAuctionJson()

    list_wb = dao_auction_json.see_all_Winning_bid()

    assert isinstance(list_wb, list)

def test_search_winning_bid():
    dao_auction_json = DaoAuctionJson()
    dao_auction_json.save_winning_bid("pudim",
                                           "Tomas",
                                           21.0,
                                           True)

    wb = dao_auction_json.search_winning_bid("Tomas")

    db = DataBaseJson()

    assert wb in db.read_database()