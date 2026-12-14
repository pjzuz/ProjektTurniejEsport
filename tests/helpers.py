from models import Team


def make_teams(count):
    return [Team(id=i, name=f"Team {i}") for i in range(1, count + 1)]
