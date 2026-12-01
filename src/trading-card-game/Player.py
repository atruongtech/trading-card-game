from __future__ import annotations

from typing import TYPE_CHECKING

from Card import Card
from Targetable import Targetable

if TYPE_CHECKING:
    from Game import Game
    from gamefield import Gamefield
    from TurnContext import TurnContext


class Player(Targetable):
    def __init__(self, name: str, deck: list[Card]) -> None:
        self._name = name
        self._maxHp = 20
        super().__init__(self._maxHp)
        self.deck = deck
        self.hand = [deck.pop(0) for _ in range(5)]


    def calculate_damage(self, damage: int, game: Game):
        self.set_current_hp(self.current_hp - damage)
        if self.current_hp <= 0:
            game.declare_loser(self)

    def is_targetable(self, gamefield: Gamefield, context: TurnContext):
        return True

    @property
    def name(self) -> str:
        return self._name