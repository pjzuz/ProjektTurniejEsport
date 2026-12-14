import pytest

from formats.base import TournamentFormat
from models import Game, Match, Schedule, Stage
from tests.helpers import make_teams
from tournament import Tournament


class FakeFormat(TournamentFormat):
    def __init__(self, finished=False):
        self.finished = finished
        self.applied_results = []

    def generateSchedule(self, teams):
        return Schedule([Match(id=1, stage=Stage.mainBracket, round=1, TeamA=teams[0], TeamB=teams[1])])

    def applyResults(self, schedule, matchId, winner):
        self.applied_results.append((matchId, winner))

    def isFinished(self, schedule):
        return self.finished

    def determineWinner(self, schedule):
        return schedule.getMatches()[0].TeamA if self.finished else None


def make_tournament(team_limit=4, fmt=None):
    return Tournament(id=1, game=Game(id=1, name="CS2"), teamLimit=team_limit, format=fmt)


def test_liczba_druzyn_rowna_limitowi_jest_dozwolona():
    tournament = make_tournament(team_limit=4, fmt=FakeFormat())
    teams = make_teams(4)

    tournament.start(teams)

    assert tournament.getSchedule() is not None


def test_przekroczenie_limitu_o_jedna_druzyne_jest_odrzucane():
    tournament = make_tournament(team_limit=4, fmt=FakeFormat())
    teams = make_teams(5)

    with pytest.raises(ValueError) as error:
        tournament.start(teams)

    assert "Przekroczono limit drużyn" in str(error.value)
    assert tournament.getSchedule() is None


def test_zdublowana_druzyna_jest_odrzucana():
    tournament = make_tournament(fmt=FakeFormat())
    team = make_teams(1)[0]

    with pytest.raises(ValueError) as error:
        tournament.start([team, team])

    assert "więcej niż raz" in str(error.value)


def test_wynik_po_zakonczeniu_turnieju_jest_odrzucany():
    fake = FakeFormat(finished=True)
    tournament = make_tournament(fmt=fake)
    teams = make_teams(2)
    tournament.start(teams)

    with pytest.raises(ValueError) as error:
        tournament.enterResult(1, teams[1])

    assert "już zakończony" in str(error.value)
    assert fake.applied_results == []
