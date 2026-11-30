from dataclasses import dataclass, field
from enum import Enum
from typing import List, Optional


class Stage(Enum):
    mainBracket = "mainBracket"
    upperBracket = "upperBracket"
    lowerBracket = "lowerBracket"
    grandFinal = "grandFinal"
    finalBracket = "finalBracket"
    league = "league"
@dataclass(frozen=True)
class Game:
    id: int
    name: str

@dataclass(frozen=True)
class Team:
    id: int
    name: str

@dataclass
class Match:
    id: int
    stage: Stage
    round: int
    TeamA: Optional[Team] = None
    TeamB: Optional[Team] = None
    winner: Optional[Team] = None

    def getLoser(self) -> Optional[Team]:
        if self.winner is None:
            return None
        return self.TeamB if self.winner == self.TeamA else self.TeamA


@dataclass
class Schedule:
    matches: List[Match] = field(default_factory=list)

    def getMatch(self, matchId: int) -> Match:
        for match in self.matches:
            if match.id == matchId:
                return match
            raise ValueError(f"Nie ma meczu o takim id {matchId}")

    def getMatches(self)->List[Match]:
        return list(self.matches)






