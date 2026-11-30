from abc import ABC, abstractmethod
from typing import List, Optional
from models import Schedule, Team

class TournamentFormat(ABC):
    @abstractmethod
    def generateSchedule(self, teams: List[Team]) -> Schedule:
        pass

    @abstractmethod
    def applyResults(self, schedule: Schedule, matchId: int, winner: Team) -> None:
        pass

    @abstractmethod
    def isFinished(self, schedule: Schedule) -> bool:
        pass

    @abstractmethod
    def determineWinner(self, schedule: Schedule) -> Optional[Team]:
        pass

