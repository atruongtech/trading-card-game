from Card import Card
from gamefield import Gamefield
from Minion import Minion
from Player import Player
from TurnContext import TurnContext, TurnPhase
from Targetable import Targetable
from minions.footman import FootManCard


import random
from typing import Callable


class Game:
    def __init__(self, on_win: Callable[[Player], None]) -> None:
        self.players = [Player(name, [FootManCard("Footman") for _ in range(20)]) for name in ("1", "2")]
        self.gamefield = Gamefield(self.players[0], self.players[1])
        self.is_over = False
        self.turn_context = TurnContext(random.choice(self.players))
        self._ready_attackers: set[Minion] = set()
        self._on_win = on_win

    @property
    def player1(self) -> Player:
        return self.players[0]

    @property
    def player2(self) -> Player:
        return self.players[1]

    @property
    def turn_player(self) -> Player:
        return self.turn_context.turn_player

    def get_opposing_player(self, player: Player) -> Player:
        return self.player1 if player != self.player1 else self.player2

    def declare_loser(self, player: Player) -> None:
        self.declare_winner(self.get_opposing_player(player))

    def declare_winner(self, player: Player) -> None:
        if self.is_over:
            return
        self.is_over = True
        self._on_win(player)

    def advance_phase(self) -> None:
        if self.is_over:
            raise ValueError("Game is over")

        context = self.turn_context
        if context.phase is TurnPhase.DRAW:
            if not self.turn_player.deck:
                self.declare_loser(self.turn_player)
                return
            self.turn_player.hand.append(self.turn_player.deck.pop(0))
            self._ready_attackers = set(self.gamefield.minions[self.turn_player])
            context.phase = TurnPhase.MAIN
            context.can_summon = True
        elif context.phase is TurnPhase.MAIN:
            context.can_summon = False
            context.phase = TurnPhase.BATTLE
        elif context.phase is TurnPhase.BATTLE:
            context.phase = TurnPhase.END
        else:
            self.turn_context = TurnContext(self.get_opposing_player(self.turn_player))

    def play_card(self, card: Card) -> None:
        if self.is_over or self.turn_context.phase is not TurnPhase.MAIN:
            raise ValueError("Cards can only be played during the main phase")
        if card not in self.turn_player.hand or not card.castable(self):
            raise ValueError("Card cannot be played")
        card.on_cast(self)
        self.turn_player.hand.remove(card)

    @property
    def attackers(self) -> list[Minion]:
        if self.is_over or self.turn_context.phase is not TurnPhase.BATTLE:
            return []
        return [minion for minion in self.gamefield.minions[self.turn_player] if minion in self._ready_attackers]

    def attack(self, attacker: Minion, target: Targetable) -> None:
        if attacker not in self.attackers:
            raise ValueError("Minion cannot attack")
        if target not in self.get_targets(self.turn_player):
            raise ValueError("Invalid attack target")
        self._ready_attackers.remove(attacker)
        target.calculate_damage(attacker.strength, self)

    def get_targets(self, player: Player) -> list[Targetable]:
        opponent = self.get_opposing_player(player)
        targets = list[Targetable]([opponent, *self.gamefield.minions[opponent]])
        return [target for target in targets if target.is_targetable(self.gamefield, self.turn_context)]