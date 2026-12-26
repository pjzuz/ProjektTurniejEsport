"""Moduł zarządzania zawodnikami oraz składami drużyn."""

from dataclasses import dataclass, field
from typing import List
from models import Game, Team


@dataclass(frozen=True)
class Player:
    """Zawodnik turnieju.

    Attributes:
        id: Unikalny identyfikator zawodnika.
        nick: Pseudonim zawodnika.
    """

    id: int
    nick: str


@dataclass
class Roster:
    """Skład drużyny w danej grze.

    Attributes:
        team: Drużyna, do której należy skład.
        game: Gra, której dotyczy skład.
        players: Lista aktywnych zawodników w składzie.
        invited: Lista zawodników zaproszonych do składu.
    """

    team: Team
    game: Game
    players: List[Player] = field(default_factory=list)
    invited: List[Player] = field(default_factory=list)


def acceptInvitation(player: Player, roster: Roster, allRosters: List[Roster]) -> None:
    """Przenosi zaproszonego zawodnika do aktywnego składu drużyny.

    Args:
        player: Zawodnik akceptujący zaproszenie.
        roster: Docelowy skład, do którego zawodnik został zaproszony.
        allRosters: Lista wszystkich istniejących składów sprawdzana pod kątem
            aktywności zawodnika w innej drużynie.

    Raises:
        ValueError: Jeśli zawodnik nie ma zaproszenia do wskazanego składu lub
            jest już aktywny w innym składzie.
    """
    if player not in roster.invited:
        raise ValueError("Gracz nia maz aproszenia do druzyny")
    for other in allRosters:
        if other is not roster and player in other.players:
            raise ValueError("Gracz jest już w innej drużynie")

    roster.invited.remove(player)
    roster.players.append(player)