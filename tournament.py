"""Moduł zawierający klasę zarządzającą przebiegiem turnieju."""

from typing import List, Optional

from formats.base import TournamentFormat
from models import Game, Schedule, Team


class Tournament:
    """Zarządza konfiguracją, przebiegiem, wynikami i wyłanianiem zwycięzcy turnieju."""

    def __init__(self, id: int, game: Game, teamLimit: int,
                 format: TournamentFormat) -> None:
        """Inicjalizuje nowy turniej.

        Args:
            id: Unikalny identyfikator turnieju.
            game: Gra, w której odbywa się turniej.
            teamLimit: Maksymalna dopuszczalna liczba drużyn (co najmniej 2).
            format: Format rozgrywek określający sposób tworzenia harmonogramu
                i rozliczania wyników.

        Raises:
            ValueError: Jeśli limit drużyn jest mniejszy niż 2.
        """
        if teamLimit < 2:
            raise ValueError("Limit drużyn musi wynosić co najmniej 2")
        self._id = id
        self._game = game
        self._teamLimit = teamLimit
        self._format = format
        self._schedule: Optional[Schedule] = None

    def setFormat(self, f: TournamentFormat) -> None:
        """Ustawia nowy format rozgrywek przed rozpoczęciem turnieju.

        Args:
            f: Nowa strategia formatu turnieju.

        Raises:
            ValueError: Jeśli turniej został już rozpoczęty.
        """
        if self._schedule is not None:
            raise ValueError("Nie można zmienić formatu po rozpoczęciu turnieju")
        self._format = f

    def start(self, teams: List[Team]) -> None:
        """Rozpoczyna turniej z podaną listą drużyn i generuje harmonogram.

        Args:
            teams: Lista unikalnych drużyn zgłoszonych do turnieju.

        Raises:
            ValueError: Jeśli turniej już się rozpoczął, zgłoszono mniej niż
                2 drużyny, przekroczono limit drużyn lub drużyna powtarza się na liście.
        """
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
        """Wprowadza wynik wskazanego meczu do aktywnego turnieju.

        Args:
            matchId: Identyfikator zakończonego meczu.
            winner: Drużyna, która wygrała mecz.

        Raises:
            ValueError: Jeśli turniej nie został jeszcze rozpoczęty, jest już
                zakończony lub wynik meczu jest nieprawidłowy.
        """
        if self._schedule is None:
            raise ValueError("Turniej nie został jeszcze rozpoczęty")
        if self._format.isFinished(self._schedule):
            raise ValueError("Turniej jest już zakończony")
        self._format.applyResults(self._schedule, matchId, winner)

    def getWinner(self) -> Optional[Team]:
        """Zwraca zwycięzcę turnieju albo None, jeśli turniej jeszcze trwa lub się nie rozpoczął."""
        if self._schedule is None:
            return None
        return self._format.determineWinner(self._schedule)

    def getSchedule(self) -> Optional[Schedule]:
        """Zwraca harmonogram turnieju albo None, jeśli turniej nie został jeszcze rozpoczęty."""
        return self._schedule
