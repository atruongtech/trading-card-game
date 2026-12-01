from Minion import Minion
from Card import Card

from ..Game import Game

class FootManMinion(Minion):
    def __init__(self):
        super().__init__("Footman", 20, 5)


class FootManCard(Card):
    def __init__(self, name: str) -> None:
        super().__init__(name)

    def castable(self, game: Game) -> bool:
        return game.turn_context.can_summon

    def on_cast(self, game: Game) -> None:
        self.__cost(game)
        game.gamefield.minions[game.turn_context.turn_player].append(FootManMinion())

    @property
    def description(self) -> str:
        return "Run-of-the-mill soldier."

    def __cost(self, game: Game):
        game.turn_context.can_summon = False