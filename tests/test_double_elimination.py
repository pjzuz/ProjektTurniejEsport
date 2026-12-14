import pytest

from formats.DoubleEliminationFormat import DoubleEliminationFormat
from tests.helpers import make_teams


def test_zwyciezca_idzie_dalej_w_gornej_a_przegrany_spada_do_dolnej():
    fmt = DoubleEliminationFormat()
    teams = make_teams(4)
    schedule = fmt.generateSchedule(teams)

    fmt.applyResults(schedule, 1, teams[0])

    assert schedule.getMatch(3).TeamA == teams[0]
    assert schedule.getMatch(4).TeamA == teams[1]


def test_druzyna_z_dolnej_drabinki_moze_wygrac_turniej():
    fmt = DoubleEliminationFormat()
    teams = make_teams(4)
    schedule = fmt.generateSchedule(teams)
    fmt.applyResults(schedule, 1, teams[0])
    fmt.applyResults(schedule, 2, teams[2])
    fmt.applyResults(schedule, 3, teams[0])
    fmt.applyResults(schedule, 4, teams[1])
    fmt.applyResults(schedule, 5, teams[1])

    fmt.applyResults(schedule, 6, teams[1])

    final = schedule.getMatch(6)
    assert (final.TeamA, final.TeamB) == (teams[0], teams[1])
    assert fmt.determineWinner(schedule) == teams[1]


def test_ponowne_wprowadzenie_wyniku_jest_odrzucane():
    fmt = DoubleEliminationFormat()
    teams = make_teams(4)
    schedule = fmt.generateSchedule(teams)
    fmt.applyResults(schedule, 1, teams[0])

    with pytest.raises(ValueError) as error:
        fmt.applyResults(schedule, 1, teams[1])

    assert "już wprowadzony" in str(error.value)
    assert schedule.getMatch(1).winner == teams[0]
