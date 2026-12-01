from .Game import Game
from .Gamefield import Gamefield
from .Targetable import Targetable
from .TurnContext import TurnContext


class Minion(Targetable):
    def __init__(self, name:str, maxHp: int, strength: int) -> None:
        self.name = name
        self.maxHp = maxHp
        self.currentHp = maxHp
        self.strength = strength

    def calculate_damage(self, damage: int, game: Game) -> None:
        self.currentHp -= damage
        if (self.currentHp <= 0):
            self.remove_self(game.gamefield)

    def remove_self(self, gamefield: Gamefield) -> None:
        gamefield.remove_minion(self)

    def is_targetable(self, gamefield: Gamefield, context: TurnContext):
        return True