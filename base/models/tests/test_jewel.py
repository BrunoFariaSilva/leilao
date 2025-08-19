from Leilao.base.models.jewel import Jewel


def test_init():
    jewel = Jewel('bolo')

    assert isinstance(jewel, Jewel)
    assert isinstance(jewel.name, str)
