from .Card import Card
from .Game import Game
from .Gamefield import Gamefield
from .Targetable import Targetable
from .TurnContext import TurnContext


class Player(Targetable):
    def __init__(self, name: str, deck: list[Card]) -> None:
        self.name = name
        self._maxHp = 20
        self.currentHp = 20
        self.deck = deck
        self.hand = [deck.pop(0) for _ in range(5)]

    def calculate_damage(self, damage: int, game: Game):
        self.currentHp -= damage
        if (self.currentHp <= 0):
            game.declare_loser(self)

    def is_targetable(self, gamefield: Gamefield, context: TurnContext):
        return True