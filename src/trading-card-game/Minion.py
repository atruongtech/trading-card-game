from __future__ import annotations

from typing import TYPE_CHECKING

from Targetable import Targetable

if TYPE_CHECKING:
    from Game import Game
    from gamefield import Gamefield
    from TurnContext import TurnContext


class Minion(Targetable):
    def __init__(self, name:str, maxHp: int, strength: int) -> None:
        super().__init__(maxHp)
        self._name = name
        self.maxHp = maxHp
        self.strength = strength

    def calculate_damage(self, damage: int, game: Game) -> None:
        self.set_current_hp(self.current_hp - damage)
        if self.current_hp <= 0:
            self.remove_self(game.gamefield)

    def remove_self(self, gamefield: Gamefield) -> None:
        gamefield.remove_minion(self)

    def is_targetable(self, gamefield: Gamefield, context: TurnContext):
        return True

    @property
    def name(self) -> str:
        return self._name