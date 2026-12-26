"""Implementacja formatu ligi punktowej (każdy z każdym)."""

from itertools import combinations
from typing import Dict, List, Optional
from formats.base import TournamentFormat
from models import Match, Schedule, Stage, Team


class PointLeagueFormat(TournamentFormat):
    """Format ligi punktowej, w której każda drużyna gra z każdą inną drużyną."""

    def __init__(self, points_per_win: int = 3) -> None:
        """Inicjalizuje format ligi punktowej.

        Args:
            points_per_win: Liczba punktów przyznawana za zwycięstwo w meczu.
        """
        self._points_per_win = points_per_win

    def generateSchedule(self, teams: List[Team]) -> Schedule:
        """Generuje harmonogram wszystkich unikalnych par drużyn w lidze.

        Args:
            teams: Lista co najmniej 2 drużyn biorących udział w lidze.

        Returns:
            Harmonogram zawierający wszystkie mecze ligowe.

        Raises:
            ValueError: Jeśli liczba drużyn jest mniejsza niż 2.
        """
        numberOfTeams = len(teams)

        if numberOfTeams < 2:
            raise ValueError("Mecz ligowy wymaga conajmniej 2 drużyn")
        matches = [
            Match(id=idx, stage=Stage.league, round=1, TeamA=teamA, TeamB=teamB)
            for idx, (teamA, teamB) in enumerate(combinations(teams, 2), start=1)
        ]
        return Schedule(matches)

    def applyResults(self, schedule: Schedule, matchId: int, winner: Team,  ) -> None:
        """Zapisuje zwycięzcę wskazanego meczu ligowego.

        Args:
            schedule: Harmonogram turnieju.
            matchId: Identyfikator rozegranego meczu.
            winner: Zwycięska drużyna meczu.

        Raises:
            ValueError: Jeśli mecz nie istnieje lub zwycięzca nie uczestniczył w meczu.
        """
        match = schedule.getMatch(matchId)
        if winner not in (match.TeamA, match.TeamB):
            raise ValueError("Zwycięzca musi być jedną z drużyn biorących udział w rozgrywce")
        match.winner = winner

    def isFinished(self, schedule: Schedule) -> bool:
        """Sprawdza, czy wszystkie mecze w lidze mają przypisanego zwycięzcę."""
        matches = schedule.getMatches()
        return bool(matches) and all(m.winner is not None for m in matches)

    def determineWinner(self, schedule: Schedule) -> Optional[Team]:
        """Zwraca drużynę z największą liczbą punktów albo None, jeśli liga trwa."""
        if not self.isFinished(schedule):
            return None

        points: Dict[Team, int] = {}
        for match in schedule.getMatches():
            if match.winner is not None:
                points[match.winner] = points.get(match.winner, 0) + self._points_per_win

        return  max(points, key=lambda t: points[t])