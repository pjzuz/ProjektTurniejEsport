"""Abstrakcyjny interfejs dla formatów rozgrywek turniejowych."""

from abc import ABC, abstractmethod
from typing import List, Optional
from models import Schedule, Team


class TournamentFormat(ABC):
    """Klasa bazowa definiująca kontrakt formatu rozgrywek w turnieju."""

    @abstractmethod
    def generateSchedule(self, teams: List[Team]) -> Schedule:
        """Generuje harmonogram meczów na podstawie listy uczestniczących drużyn.

        Args:
            teams: Lista drużyn biorących udział w turnieju.

        Returns:
            Wygenerowany obiekt Schedule.
        """
        pass

    @abstractmethod
    def applyResults(self, schedule: Schedule, matchId: int, winner: Team) -> None:
        """Rejestruje wynik meczu w harmonogramie i aktualizuje dalsze rundy.

        Args:
            schedule: Harmonogram turnieju podlegający aktualizacji.
            matchId: Identyfikator rozegranego meczu.
            winner: Drużyna, która wygrała mecz.
        """
        pass

    @abstractmethod
    def isFinished(self, schedule: Schedule) -> bool:
        """Sprawdza, czy turniej w danym formacie został zakończony.

        Args:
            schedule: Harmonogram turnieju.

        Returns:
            True, jeśli turniej dobiegł końca, w przeciwnym razie False.
        """
        pass

    @abstractmethod
    def determineWinner(self, schedule: Schedule) -> Optional[Team]:
        """Wyznacza zwycięzcę turnieju na podstawie harmonogramu.

        Args:
            schedule: Harmonogram turnieju.

        Returns:
            Zwycięska drużyna albo None, jeśli turniej nie jest jeszcze zakończony.
        """
        pass

