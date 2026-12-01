from .Player import Player
from .Minion import Minion


class Gamefield:
    def __init__(self, player1: Player, player2: Player):
        self.minions: dict[Player, list[Minion]] = {player1: [], player2: []}

    def add_minion(self, player: Player, minion: Minion) -> None:
        if minion in self.minions[player]:
            raise ValueError("Minion already on field")
        self.minions[player].append(minion)

    def remove_minion(self, minion: Minion) -> None:
        for minions in self.minions.values():
            if minion in minions:
                minions.remove(minion)