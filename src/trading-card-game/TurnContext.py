from Player import Player

from dataclasses import dataclass
from enum import Enum, auto


class TurnPhase(Enum):
    DRAW = auto()
    MAIN = auto()
    BATTLE = auto()
    END = auto()


@dataclass
class TurnContext:
    turn_player: Player
    phase: TurnPhase = TurnPhase.DRAW
    can_summon: bool = False