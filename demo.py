from formats.DoubleEliminationFormat import DoubleEliminationFormat
from formats.PointLeagueFormat import PointLeagueFormat
from formats.SingleEliminationFormat import SingleElimination
from models import Game, Team
from tournament import Tournament


def name(team):
    return team.name if team is not None else "?"


def printSchedule(tournament):
    for m in tournament.getSchedule().getMatches():
        winner = f"  -> wygrywa {m.winner.name}" if m.winner is not None else ""
        print(f"  #{m.id:<2} {m.stage.name:<12} runda {m.round}: "
              f"{name(m.TeamA)} vs {name(m.TeamB)}{winner}")


def playAll(tournament):
    """Rozgrywa wszystkie gotowe mecze; wygrywa drużyna o niższym id."""
    while tournament.getWinner() is None:
        ready = [m for m in tournament.getSchedule().getMatches()
                 if m.TeamA is not None and m.TeamB is not None and m.winner is None]
        match = ready[0]
        winner = min(match.TeamA, match.TeamB, key=lambda t: t.id)
        tournament.enterResult(match.id, winner)


def runDemo(title, fmt, teams):
    print(f"\n=== {title} ===")
    tournament = Tournament(id=1, game=Game(id=1, name="Counter Strike 2"), teamLimit=8)
    tournament.setFormat(fmt)
    tournament.start(teams)
    print(f"Harmonogram po starcie ({len(tournament.getSchedule().getMatches())} meczów):")
    printSchedule(tournament)
    print(f"Zwycięzca przed rozegraniem meczów: {tournament.getWinner()}")

    playAll(tournament)
    print("Harmonogram po rozegraniu wszystkich meczów:")
    printSchedule(tournament)
    print(f"ZWYCIĘZCA: {tournament.getWinner().name}")


def runDoubleEliminationStepByStep(teams):
    print("\n=== Double elimination krok po kroku (4 drużyny) ===")
    tournament = Tournament(id=2, game=Game(id=2, name="Valorant"), teamLimit=4)
    tournament.setFormat(DoubleEliminationFormat())
    tournament.start(teams[:4])

    tournament.enterResult(1, teams[0])
    tournament.enterResult(2, teams[3])
    print("Po meczach #1 i #2 przegrani trafiają do dolnej drabinki:")
    printSchedule(tournament)

    print("\nPróba wprowadzenia błędnego wyniku (zwycięzca spoza meczu):")
    try:
        tournament.enterResult(4, teams[0])
    except ValueError as e:
        print(f"  Błąd: {e}")


def main():
    teams = [Team(id=i, name=f"Team {i}") for i in range(1, 9)]
    runDemo("Double elimination, 8 drużyn", DoubleEliminationFormat(), teams)
    runDoubleEliminationStepByStep(teams)
    runDemo("Ten sam turniej w formacie single elimination", SingleElimination(), teams)
    runDemo("Ten sam turniej jako liga punktowa (4 drużyny)", PointLeagueFormat(), teams[:4])


if __name__ == "__main__":
    main()
