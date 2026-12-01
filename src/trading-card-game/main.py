#!/usr/bin/env python3
"""Entry point for the trading card game."""

from __future__ import annotations

from Game import Game
from Targetable import Targetable
from Player import Player
from TurnContext import TurnPhase


def _choose(prompt: str, labels: list[str], pass_label: str) -> int | None:
    for number, label in enumerate(labels, start=1):
        print(f"  {number}. {label}")
    print(f"  0. {pass_label}")
    while True:
        choice = input(f"{prompt}: ").strip()
        try:
            number = int(choice)
        except ValueError:
            number = -1
        if number == 0:
            return None
        if 1 <= number <= len(labels):
            return number - 1
        print(f"Enter a number from 0 to {len(labels)}.")


def _play_cards(game: Game) -> None:
    while not game.is_over:
        cards = [card for card in game.turn_player.hand if card.castable(game)]
        if not cards:
            return
        choice = _choose("Play a card", [card.name for card in cards], "Pass")
        if choice is None:
            return
        game.play_card(cards[choice])
        print(f"Played {cards[choice].name}.")


def _target_label(target: Targetable) -> str:
    name = f"Player {target.name}" if isinstance(target, Player) else target.name
    return f"{name} (HP {max(0, target.current_hp)})"


def _battle(game: Game) -> None:
    while attackers := game.attackers:
        targets = game.get_targets(game.turn_player)
        if not targets:
            return
        choice = _choose("Choose attacker", [_target_label(minion) for minion in attackers], "Pass")
        if choice is None:
            return
        target_choice = _choose("Choose target", [_target_label(target) for target in targets], "Back")
        if target_choice is not None:
            target = targets[target_choice]
            game.attack(attackers[choice], target)
            if not game.is_over:
                print(f"Attacked {_target_label(target)}.")



def main() -> int:
    """Run the game loop."""
    print("Welcome to the Trading Card Game!")
    game = Game(lambda player: print(f"Player {player.name} wins!"))
    try:
        while not game.is_over:
            phase = game.turn_context.phase
            if phase is TurnPhase.DRAW:
                print(f"\n{_target_label(game.turn_player)}'s turn")
            print(f"{phase.name.title()} phase")
            if phase is TurnPhase.MAIN:
                _play_cards(game)
            elif phase is TurnPhase.BATTLE:
                _battle(game)
            if not game.is_over:
                game.advance_phase()
                if phase is TurnPhase.DRAW and not game.is_over:
                    print(f"Drew {game.turn_player.hand[-1].name}.")
    except EOFError:
        print("\nGame ended: no more input.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
