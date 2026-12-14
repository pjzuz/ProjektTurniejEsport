import pytest

from formats.PointLeagueFormat import PointLeagueFormat
from tests.helpers import make_teams


def test_kazda_druzyna_gra_z_kazda_dokladnie_raz():
    fmt = PointLeagueFormat()
    teams = make_teams(4)

    schedule = fmt.generateSchedule(teams)

    pairs = [frozenset((m.TeamA, m.TeamB)) for m in schedule.getMatches()]
    assert len(pairs) == 6
    assert len(set(pairs)) == 6


def test_wygrywa_druzyna_z_najwieksza_liczba_punktow():
    fmt = PointLeagueFormat()
    teams = make_teams(3)
    schedule = fmt.generateSchedule(teams)

    fmt.applyResults(schedule, 1, teams[1])
    fmt.applyResults(schedule, 2, teams[2])
    fmt.applyResults(schedule, 3, teams[1])

    assert fmt.isFinished(schedule) is True
    assert fmt.determineWinner(schedule) == teams[1]


def test_liga_z_jedna_druzyna_jest_odrzucana():
    fmt = PointLeagueFormat()
    teams = make_teams(1)

    with pytest.raises(ValueError) as error:
        fmt.generateSchedule(teams)

    assert "2 drużyn" in str(error.value)
