from __future__ import annotations

from typing import TYPE_CHECKING

from Minion import Minion
from Card import Card

if TYPE_CHECKING:
    from Game import Game

class FootManMinion(Minion):
    def __init__(self):
        super().__init__("Footman", 20, 5)


class FootManCard(Card):
    def __init__(self, name: str) -> None:
        super().__init__(name)

    def castable(self, game: Game) -> bool:
        return game.turn_context.can_summon

    def on_cast(self, game: Game) -> None:
        game.gamefield.add_minion(game.turn_player, FootManMinion())
        game.turn_context.can_summon = False

    @property
    def description(self) -> str:
        return "Run-of-the-mill soldier."
