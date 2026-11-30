from typing import List, Optional

from formats.base import TournamentFormat
from models import Game, Schedule, Team


class Tournament:
    def __init__(self, id: int, game: Game, teamLimit: int,
                 format: Optional[TournamentFormat] = None) -> None:
        if teamLimit < 2:
            raise ValueError("Limit drużyn musi wynosić co najmniej 2")
        self._id = id
        self._game = game
        self._teamLimit = teamLimit
        self._format = format
        self._schedule: Optional[Schedule] = None

    def setFormat(self, f: TournamentFormat) -> None:
        if self._schedule is not None:
            raise ValueError("Nie można zmienić formatu po rozpoczęciu turnieju")
        self._format = f

    def start(self, teams: List[Team]) -> None:
        if self._format is None:
            raise ValueError("Przed startem trzeba ustawić format turnieju")
        if self._schedule is not None:
            raise ValueError("Turniej został już rozpoczęty")
        if len(teams) < 2:
            raise ValueError("Do rozpoczęcia turnieju potrzeba co najmniej 2 drużyn")
        if len(teams) > self._teamLimit:
            raise ValueError(f"Przekroczono limit drużyn ({self._teamLimit})")
        if len(set(teams)) != len(teams):
            raise ValueError("Ta sama drużyna została zgłoszona więcej niż raz")
        self._schedule = self._format.generateSchedule(teams)

    def enterResult(self, matchId: int, winner: Team) -> None:
        if self._schedule is None:
            raise ValueError("Turniej nie został jeszcze rozpoczęty")
        if self._format.isFinished(self._schedule):
            raise ValueError("Turniej jest już zakończony")
        self._format.applyResults(self._schedule, matchId, winner)

    def getWinner(self) -> Optional[Team]:
        """Zwycięzca turnieju albo None, jeśli turniej jeszcze trwa."""
        if self._schedule is None:
            return None
        return self._format.determineWinner(self._schedule)

    def getSchedule(self) -> Optional[Schedule]:
        return self._schedule
