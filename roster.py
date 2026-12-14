from dataclasses import dataclass, field
from typing import List
from models import Game, Team

@dataclass(frozen = True)
class Player:
    """Zawodnik turnieju"""
    id: int
    nick: str

@dataclass
class Roster:
    """Sklad duzyny w danej grze"""
    team: Team
    game: Game
    players: List[Player] = field(default_factory=list)
    invited: List[Player] = field(default_factory=list)

def acceptInvitation(player: Player, roster: Roster, allRosters: List[Roster]) -> None:
    """
    Przyjmuje zaproszenie gracza do druzyny, 
    wyrzuca ValueError jezeli gracz nie ma zaproszenia albo 
    jest już aktywny w innym składzie
    """
    if player not in roster.invited:
        raise ValueError("Gracz nia maz aproszenia do druzyny")
    for other in allRosters:
        if other is not roster and player in other.players:
            raise ValueError("Gracz jest już w innej drużynie")

    roster.invited.remove(player)
    roster.players.append(player)
    