from Leilao.base.models.winner import Winner


def test_init():
    winner = Winner("fulano")

    assert isinstance(winner.name, str)