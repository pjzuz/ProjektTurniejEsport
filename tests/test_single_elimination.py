import pytest

from formats.SingleEliminationFormat import SingleElimination
from tests.helpers import make_teams


def test_zwyciezcy_polfinalow_trafiaja_do_finalu():
    fmt = SingleElimination()
    teams = make_teams(4)
    schedule = fmt.generateSchedule(teams)

    fmt.applyResults(schedule, 1, teams[0])
    fmt.applyResults(schedule, 2, teams[3])

    final = schedule.getMatch(3)
    assert (final.TeamA, final.TeamB) == (teams[0], teams[3])
    assert fmt.isFinished(schedule) is False


def test_zwyciezca_finalu_wygrywa_turniej():
    fmt = SingleElimination()
    teams = make_teams(4)
    schedule = fmt.generateSchedule(teams)
    fmt.applyResults(schedule, 1, teams[0])
    fmt.applyResults(schedule, 2, teams[2])

    fmt.applyResults(schedule, 3, teams[2])

    assert fmt.isFinished(schedule) is True
    assert fmt.determineWinner(schedule) == teams[2]


def test_dwie_druzyny_to_jeden_mecz_bedacy_od_razu_finalem():
    fmt = SingleElimination()
    teams = make_teams(2)
    schedule = fmt.generateSchedule(teams)

    fmt.applyResults(schedule, 1, teams[1])

    assert len(schedule.getMatches()) == 1
    assert fmt.determineWinner(schedule) == teams[1]


def test_liczba_druzyn_niebedaca_potega_2_jest_odrzucana():
    fmt = SingleElimination()
    teams = make_teams(3)

    with pytest.raises(ValueError) as error:
        fmt.generateSchedule(teams)

    assert "potęgą 2" in str(error.value)


def test_zwyciezca_spoza_meczu_jest_odrzucany():
    fmt = SingleElimination()
    teams = make_teams(4)
    schedule = fmt.generateSchedule(teams)

    with pytest.raises(ValueError) as error:
        fmt.applyResults(schedule, 1, teams[2])

    assert "Zwycięzca musi być jedną z drużyn" in str(error.value)
    assert schedule.getMatch(1).winner is None
