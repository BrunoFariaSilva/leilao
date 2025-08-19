from datetime import datetime
from Leilao.base.models.jewel import Jewel
from Leilao.base.models.winner import Winner
from Leilao.base.models.winning_bid import WinningBid


def test_init():
    jewel = Jewel("bolo")
    winner = Winner("fulano")
    date_time = datetime(2025, 8, 13, 7, 35, 0)

    winning_bid = WinningBid(jewel, winner, 20.0, date_time, False)

    assert isinstance(winning_bid.jewel, Jewel)
    assert isinstance(winning_bid.winner, Winner)
    assert isinstance(winning_bid.price, float)
    assert isinstance(winning_bid.date_time, datetime)
    assert isinstance(winning_bid.payment, bool)