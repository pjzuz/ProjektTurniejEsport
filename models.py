"""Modele domenowe opisujące turniej, drużyny, mecze oraz harmonogram rozgrywek."""

from dataclasses import dataclass, field
from enum import Enum
from typing import List, Optional


class Stage(Enum):
    """Etap rozgrywek turniejowych przypisany do meczu."""

    mainBracket = "mainBracket"
    upperBracket = "upperBracket"
    lowerBracket = "lowerBracket"
    grandFinal = "grandFinal"
    finalBracket = "finalBracket"
    league = "league"


@dataclass(frozen=True)
class Game:
    """Reprezentuje grę komputerową obsługiwaną przez turniej.

    Attributes:
        id: Unikalny identyfikator gry.
        name: Nazwa gry.
    """

    id: int
    name: str


@dataclass(frozen=True)
class Team:
    """Reprezentuje drużynę biorącą udział w turnieju.

    Attributes:
        id: Unikalny identyfikator drużyny.
        name: Nazwa drużyny.
    """

    id: int
    name: str


@dataclass
class Match:
    """Reprezentuje pojedynczy mecz pomiędzy dwiema drużynami.

    Attributes:
        id: Unikalny identyfikator meczu w harmonogramie.
        stage: Etap turnieju, w którym odbywa się mecz.
        round: Numer rundy w ramach danego etapu.
        TeamA: Pierwsza drużyna (lub None, jeśli nie została jeszcze wyłoniona).
        TeamB: Druga drużyna (lub None, jeśli nie została jeszcze wyłoniona).
        winner: Zwycięska drużyna po zakończeniu meczu albo None.
    """

    id: int
    stage: Stage
    round: int
    TeamA: Optional[Team] = None
    TeamB: Optional[Team] = None
    winner: Optional[Team] = None

    def getLoser(self) -> Optional[Team]:
        """Zwraca przegraną drużynę albo None, jeśli wynik meczu nie został jeszcze ustalony."""
        if self.winner is None:
            return None
        return self.TeamB if self.winner == self.TeamA else self.TeamA


@dataclass
class Schedule:
    """Harmonogram przechowujący listę meczów w turnieju.

    Attributes:
        matches: Lista meczów wchodzących w skład harmonogramu.
    """

    matches: List[Match] = field(default_factory=list)

    def getMatch(self, matchId: int) -> Match:
        """Zwraca mecz o podanym identyfikatorze.

        Args:
            matchId: Identyfikator szukanego meczu.

        Returns:
            Obiekt Match odpowiadający podanemu identyfikatorowi.

        Raises:
            ValueError: Jeśli w harmonogramie nie istnieje mecz o podanym identyfikatorze.
        """
        for match in self.matches:
            if match.id == matchId:
                return match
        raise ValueError(f"Nie ma meczu o takim id {matchId}")

    def getMatches(self) -> List[Match]:
        """Zwraca kopię listy wszystkich meczów w harmonogramie."""
        return list(self.matches)






