
"""Targetable game entities."""
from __future__ import annotations
from abc import ABC, abstractmethod

from .Game import Game
from .Gamefield import Gamefield
from .TurnContext import TurnContext

class Targetable(ABC):
    @abstractmethod
    def calculate_damage(self, damage: int, game: Game) -> None:
        pass

    @abstractmethod
    def is_targetable(self, gamefield: Gamefield, context: TurnContext) -> bool:
        pass




