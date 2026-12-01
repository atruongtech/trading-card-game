from .Gamefield import Gamefield
from .Player import Player
from .TurnContext import TurnContext
from .Targetable import Targetable


import random
from typing import Callable


class Game:
    def __init__(self, on_win: Callable[[Player], None]) -> None:
        self.players = [Player("1", []), Player("2", [])]
        self.gamefield = Gamefield(self.players[0], self.players[1])
        self.is_over = False
        self._turn_player = self.players[random.randrange(2)]
        self.turn_context = TurnContext(self._turn_player, True, self.get_targets(self._turn_player))
        self._on_win = on_win

    @property
    def player1(self) -> Player:
        return self.players[0]

    @property
    def player2(self) -> Player:
        return self.players[1]

    @property
    def turn_player(self) -> Player:
        return self._turn_player

    def get_opposing_player(self, player: Player) -> Player:
        return self.player1 if player != self.player1 else self.player2

    def declare_loser(self, player: Player):
        winner = next((x for x in self.players if x != player))
        self.declare_winner(winner)

    def declare_winner(self, player: Player):
        self.is_over = True
        self._on_win(player)

    def _set_turn_player(self, player: Player) -> None:
        self._turn_player = player

    def get_targets(self, player: Player) -> list[Targetable]:
        target_player = self.player1 if player != self.player1 else self.player2
        minions = list[Targetable]([target_player, minion for minion in self.gamefield.minions[target_player]])
        return minions