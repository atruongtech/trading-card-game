
"""Targetable game entities."""
from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from Game import Game
    from gamefield import Gamefield
    from TurnContext import TurnContext

class Targetable(ABC):
    def __init__(self, current_hp: int) -> None:
        self._current_hp = current_hp

    @abstractmethod
    def calculate_damage(self, damage: int, game: Game) -> None:
        pass

    @abstractmethod
    def is_targetable(self, gamefield: Gamefield, context: TurnContext) -> bool:
        pass

    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @property
    def current_hp(self) -> int:
        return self._current_hp

    def set_current_hp(self, current_hp: int) -> None:
        self._current_hp = current_hp
