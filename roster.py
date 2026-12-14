from dataclasses import dataclass, field
from typing import List
from models import Game, Team

@dataclass(frozen = True)
class Player:
    id: int
    nick: str

@dataclass
class Roster:
    team: Team
    game: Game
    players: List[Player] = field(default_factory=list)
    invited: List[Player] = field(default_factory=list)

def acceptInvitation(player: Player, roster: Roster, allRosters: List[Roster]) -> None:
    raise NotImplementedError