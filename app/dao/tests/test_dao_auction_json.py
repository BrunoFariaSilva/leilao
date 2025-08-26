from Leilao.app.dao.dao_winning_bid import DaoWinningBid
from Leilao.base.database.json.winning_bid_table_json import WinningBidTable
from Leilao.base.models.winning_bid import WinningBid


def test_save_winning_bid():
    dao_auction_json = DaoWinningBid()
    db = WinningBidTable()

    #date = datetime(2025,8,14)

    wb = dao_auction_json.save_winning_bid("bolo",
                                 "Antao",
                                 20.0,
                                 True)

    list_db = db.read_table()

    assert wb in list_db
        
def test_delete_winning_bid():
    dao_auction_json = DaoWinningBid()
    db = WinningBidTable()
    wb = WinningBid("bolo","Antao",20.0,True)

    dao_auction_json.delete_winning_bid(wb)

    assert  wb.convert_winning_bid_to_dictionary() not in db.read_table()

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
    dao_auction_json = DaoWinningBid()

    list_wb = dao_auction_json.see_all_Winning_bid()

    assert isinstance(list_wb, list)

def test_search_winning_bid():
    dao_auction_json = DaoWinningBid()
    dao_auction_json.save_winning_bid("pudim",
                                           "Tomas",
                                           21.0,
                                           True)

    wb = dao_auction_json.search_winning_bid("Tomas")

    db = WinningBidTable()

    assert wb in db.read_table()