from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from Game import Game

class Card(ABC):
    def __init__(self, name: str) -> None:
        self.name = name

    @abstractmethod
    def castable(self, game: Game) -> bool:
        pass

    @abstractmethod
    def on_cast(self, game: Game) -> None:
        pass

    @property
    @abstractmethod
    def description(self) -> str:
        pass 