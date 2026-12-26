"""Implementacja formatu pojedynczej eliminacji (single elimination)."""

from typing import List, Optional
from formats.base import TournamentFormat
from models import Match, Schedule, Stage, Team


class SingleElimination(TournamentFormat):
    """Format turniejowy pojedynczej eliminacji, w którym przegrana eliminuje drużynę."""

    def generateSchedule(self, teams: List[Team]) -> Schedule:
        """Generuje drabinkę pojedynczej eliminacji dla podanych drużyn.

        Args:
            teams: Lista drużyn o liczebności będącej potęgą liczby 2 (co najmniej 2).

        Returns:
            Harmonogram z wypełnioną pierwszą rundą i pustymi slotami na kolejne etapy.

        Raises:
            ValueError: Jeśli liczba drużyn jest mniejsza niż 2 lub nie jest potęgą liczby 2.
        """
        numberOfTeams = len(teams)
        if numberOfTeams < 2 or (numberOfTeams & (numberOfTeams - 1)) != 0:
            raise ValueError("Drabinka pojedynczej eliminacji wymaga ilości drużyn będącej potęgą 2")

        matches: List[Match] = []
        matchId: int = 1
        roundNumber: int = 1
        matchesInRound = numberOfTeams // 2

        for i in range(0, numberOfTeams, 2):
            matches.append(Match(id = matchId, stage= Stage.mainBracket, round = roundNumber, TeamA= teams[i], TeamB= teams[i+1]))
            matchId += 1

        matchesInRound //= 2
        while matchesInRound >= 1:
            roundNumber += 1
            for _ in range(matchesInRound):
                matches.append(Match(id=matchId, stage= Stage.mainBracket, round = roundNumber))
                matchId += 1
            matchesInRound //= 2

        return Schedule(matches)


    def applyResults(self, schedule: Schedule, matchId: int, winner: Team,  ) -> None:
        """Zapisuje zwycięzcę meczu i przenosi go do kolejnej rundy drabinki.

        Args:
            schedule: Harmonogram turnieju.
            matchId: Identyfikator rozegranego meczu.
            winner: Zwycięska drużyna meczu.

        Raises:
            ValueError: Jeśli mecz nie istnieje lub zwycięzca nie należy do drużyn meczu.
        """
        match = schedule.getMatch(matchId)

        if winner not in (match.TeamA, match.TeamB):
            raise ValueError("Zwycięzca musi być jedną z drużyn biorących udział w rozgrywce")
        match.winner = winner

        currentRoundMatches = [m for m in schedule.getMatches() if m.round == match.round]
        nextRoundMatches = [m for m in schedule.getMatches() if m.round == match.round + 1]

        if nextRoundMatches:
            idx = currentRoundMatches.index(match)
            targetMatch = nextRoundMatches[idx // 2]

            if idx % 2 == 0:
                targetMatch.TeamA = winner
            else:
                targetMatch.TeamB = winner


    def isFinished(self, schedule: Schedule) -> bool:
        """Sprawdza, czy mecz finałowy w drabince ma już wyłonionego zwycięzcę."""
        matches = schedule.getMatches()
        return bool(matches) and matches[-1].winner is not None

    def determineWinner(self, schedule: Schedule) -> Optional[Team]:
        """Zwraca zwycięzcę meczu finałowego albo None, jeśli turniej jeszcze trwa."""
        if not self.isFinished(schedule):
            return None
        else:
            return  schedule.getMatches()[-1].winner

