import pytest

from models import Game,Team
from roster import Player,Roster,acceptInvitation

def test_przyjecie_zaproszenia_dodaje_gracza_do_skladu():
    gra = Game(id=1, name="CS2")
    druzyna = Team(id=1, name="Druzyna 1")
    konrad = Player(id=1,nick="Konrad")
    roster = Roster(team=druzyna, game=gra, invited=[konrad])

    acceptInvitation(konrad, roster, [roster])

    assert konrad in roster.players
    assert konrad not in roster.invited


def test_brak_zaproszenia_rzuca_blad():
    gra = Game(id=1, name="CS2")
    druzyna = Team(id=1, name="Druzyna 1")
    konrad = Player(id=1, nick="Konrad")
    roster = Roster(team=druzyna, game=gra)

    with pytest.raises(ValueError):
        acceptInvitation(konrad, roster, [roster])


def test_gracz_aktywny_w_innej_druzynie_rzuca_blad():
    gra = Game(id=1, name="CS2")
    konrad = Player(id=1, nick="Konrad")
    stary_sklad = Roster(team=Team(id=1, name="Druzyna 1"), game=gra, players=[konrad])
    nowy_sklad = Roster(team=Team(id=2, name="Druzyna 2"), game=gra, invited=[konrad])

    with pytest.raises(ValueError):
        acceptInvitation(konrad, nowy_sklad, [stary_sklad, nowy_sklad])