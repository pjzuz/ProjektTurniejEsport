"""Implementacja formatu podwójnej eliminacji (double elimination)."""

from typing import List, Optional
from formats.base import TournamentFormat
from models import Match, Schedule, Stage, Team


class DoubleEliminationFormat(TournamentFormat):
    """Format turniejowy podwójnej eliminacji z drabinką górną, dolną oraz wielkim finałem."""

    def generateSchedule(self, teams: List[Team]) -> Schedule:
        """Generuje pełny harmonogram podwójnej eliminacji.

        Tworzy mecze górnej drabinki, dolnej drabinki oraz wielkiego finału.

        Args:
            teams: Lista drużyn o liczebności będącej potęgą liczby 2 (minimum 4).

        Returns:
            Wygenerowany harmonogram Schedule.

        Raises:
            ValueError: Jeśli liczba drużyn jest mniejsza niż 4 lub nie jest potęgą liczby 2.
        """
        numberOfTeams = len(teams)
        if numberOfTeams < 4 or (numberOfTeams & (numberOfTeams - 1)) != 0:
            raise ValueError("Drabinka podwójnej eliminacji wymaga ilości drużyn będącej potęgą 2 (minimum 4)")

        upperRounds = numberOfTeams.bit_length() - 1
        matches: List[Match] = []
        matchId: int = 1

        # Drabinka górna
        matchesInRound = numberOfTeams // 2
        for roundNumber in range(1, upperRounds + 1):
            for i in range(matchesInRound):
                if roundNumber == 1:
                    matches.append(Match(id=matchId, stage=Stage.upperBracket, round=1,
                                         TeamA=teams[2 * i], TeamB=teams[2 * i + 1]))
                else:
                    matches.append(Match(id=matchId, stage=Stage.upperBracket, round=roundNumber))
                matchId += 1
            matchesInRound //= 2

        # Drabinka dolna
        for j in range(1, upperRounds):
            matchesInLowerRound = numberOfTeams // (2 ** (j + 1))
            for roundNumber in (2 * j - 1, 2 * j):
                for _ in range(matchesInLowerRound):
                    matches.append(Match(id=matchId, stage=Stage.lowerBracket, round=roundNumber))
                    matchId += 1

        # final
        matches.append(Match(id=matchId, stage=Stage.grandFinal, round=1))

        return Schedule(matches)

    def applyResults(self, schedule: Schedule, matchId: int, winner: Team) -> None:
        """Zapisuje wynik meczu i przemieszcza zwycięzcę oraz przegranego w drabinkach.

        Args:
            schedule: Harmonogram turnieju.
            matchId: Identyfikator rozegranego meczu.
            winner: Zwycięska drużyna meczu.

        Raises:
            ValueError: Jeśli mecz nie istnieje, nie ma jeszcze przypisanych obu
                drużyn, wynik został już wprowadzony albo zwycięzca nie należy
                do drużyn uczestniczących w meczu.
        """
        match = schedule.getMatch(matchId)

        if match.TeamA is None or match.TeamB is None:
            raise ValueError("Mecz nie ma jeszcze ustalonych obu drużyn")
        if match.winner is not None:
            raise ValueError("Wynik tego meczu został już wprowadzony")
        if winner not in (match.TeamA, match.TeamB):
            raise ValueError("Zwycięzca musi być jedną z drużyn biorących udział w rozgrywce")

        match.winner = winner
        loser = match.TeamB if winner == match.TeamA else match.TeamA

        upperRounds = max(m.round for m in schedule.getMatches() if m.stage == Stage.upperBracket)
        lastLowerRound = 2 * (upperRounds - 1)
        index = self._indexInRound(schedule, match)

        if match.stage == Stage.upperBracket:
            # Zwycięzca idzie dalej w górnej drabince
            if match.round < upperRounds:
                self._place(schedule, Stage.upperBracket, match.round + 1, index // 2, index % 2 == 0, winner)
            else:
                self._place(schedule, Stage.grandFinal, 1, 0, True, winner)

            # Przegrany spada do dolnej drabinki.
            if match.round == 1:
                self._place(schedule, Stage.lowerBracket, 1, index // 2, index % 2 == 0, loser)
            else:
                self._place(schedule, Stage.lowerBracket, 2 * (match.round - 1), index, False, loser)

        elif match.stage == Stage.lowerBracket:
            # Przegrany odpada
            if match.round == lastLowerRound:
                self._place(schedule, Stage.grandFinal, 1, 0, False, winner)
            elif match.round % 2 == 1:
                self._place(schedule, Stage.lowerBracket, match.round + 1, index, True, winner)
            else:
                self._place(schedule, Stage.lowerBracket, match.round + 1, index // 2, index % 2 == 0, winner)

        # final

    def isFinished(self, schedule: Schedule) -> bool:
        """Sprawdza, czy wielki finał ma już ustalonego zwycięzcę."""
        matches = schedule.getMatches()
        return bool(matches) and matches[-1].winner is not None

    def determineWinner(self, schedule: Schedule) -> Optional[Team]:
        """Zwraca zwycięzcę wielkiego finału albo None, jeśli turniej jeszcze trwa."""
        if not self.isFinished(schedule):
            return None
        return schedule.getMatches()[-1].winner

    @staticmethod
    def _roundMatches(schedule: Schedule, stage: Stage, roundNumber: int) -> List[Match]:
        return [m for m in schedule.getMatches() if m.stage == stage and m.round == roundNumber]

    def _indexInRound(self, schedule: Schedule, match: Match) -> int:
        return self._roundMatches(schedule, match.stage, match.round).index(match)

    def _place(self, schedule: Schedule, stage: Stage, roundNumber: int,
               index: int, asTeamA: bool, team: Team) -> None:
        target = self._roundMatches(schedule, stage, roundNumber)[index]
        if asTeamA:
            target.TeamA = team
        else:
            target.TeamB = team
