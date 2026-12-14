import unittest

from formats.SingleEliminationFormat import SingleElimination
from models import Game, Team
from tournament import Tournament


class EnterResultScenarioTest(unittest.TestCase):
    """US-07, SYS-09, SYS-10: wyniki aktualizują drabinkę i wyłaniają zwycięzcę."""

    def test_tournament_from_start_to_winner(self):
        # Arrange
        teams = [Team(i, f"Team {i}") for i in range(1, 5)]
        tournament = Tournament(1, Game(1, "CS2"), 4, SingleElimination())
        tournament.start(teams)

        # Act
        tournament.enterResult(1, teams[0])
        tournament.enterResult(2, teams[2])
        winner_before_final = tournament.getWinner()
        final = tournament.getSchedule().getMatch(3)
        finalists = (final.TeamA, final.TeamB)
        tournament.enterResult(3, teams[2])

        # Assert
        self.assertIsNone(winner_before_final)
        self.assertEqual(finalists, (teams[0], teams[2]))
        self.assertEqual(tournament.getWinner(), teams[2])


if __name__ == "__main__":
    unittest.main()