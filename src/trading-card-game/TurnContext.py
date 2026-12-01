from .Player import Player
from .Targetable import Targetable


from dataclasses import dataclass


@dataclass
class TurnContext:
    turn_player: Player
    can_summon: bool
    can_attack: list[Targetable]