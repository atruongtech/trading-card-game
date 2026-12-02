import unittest

from Game import Game
from minions.footman import FootManCard, FootManMinion
from TurnContext import TurnPhase
from Card import Card
from Player import Player


class GameTests(unittest.TestCase):
    def setUp(self):
        self.winners = list[Player]()
        self.game = Game(self.winners.append)
        self.player = self.game.turn_player
        self.opponent = self.game.get_opposing_player(self.player)

    def test_independent_starting_decks(self):
        cards = list[Card]()
        for player in self.game.players:
            self.assertEqual(len(player.hand), 5)
            self.assertEqual(len(player.deck), 15)
            cards.extend(player.hand + player.deck)
        self.assertTrue(all(isinstance(card, FootManCard) for card in cards))
        self.assertEqual(len({id(card) for card in cards}), 40)

    def test_phases_repeat_and_each_player_draws_once(self):
        for player in (self.player, self.opponent, self.player):
            self.assertIs(self.game.turn_player, player)
            top_card = player.deck[0]
            remaining = len(player.deck)
            for phase in (TurnPhase.DRAW, TurnPhase.MAIN, TurnPhase.BATTLE, TurnPhase.END):
                self.assertIs(self.game.turn_context.phase, phase)
                self.assertIs(self.game.turn_player, player)
                self.game.advance_phase()
            self.assertIs(player.hand[-1], top_card)
            self.assertEqual(len(player.deck), remaining - 1)

    def test_only_one_footman_can_be_played_from_active_hand_in_main_phase(self):
        card, second = self.player.hand[:2]
        with self.assertRaises(ValueError):
            self.game.play_card(card)
        self.game.advance_phase()
        with self.assertRaises(ValueError):
            self.game.play_card(self.opponent.hand[0])
        self.game.play_card(card)
        with self.assertRaises(ValueError):
            self.game.play_card(second)
        self.assertNotIn(card, self.player.hand)
        self.assertIn(second, self.player.hand)
        self.assertEqual([minion.name for minion in self.game.gamefield.minions[self.player]], ["Footman"])

    def test_empty_deck_draw_ends_game_once(self):
        self.player.deck.clear()
        self.game.advance_phase()
        self.assertTrue(self.game.is_over)
        self.assertEqual(self.winners, [self.opponent])
        with self.assertRaises(ValueError):
            self.game.advance_phase()
        with self.assertRaises(ValueError):
            self.game.play_card(self.player.hand[0])
        self.assertEqual(self.winners, [self.opponent])

    def test_minion_attacks_once_starting_on_its_next_turn(self):
        self.game.advance_phase()
        self.game.play_card(self.player.hand[0])
        attacker = self.game.gamefield.minions[self.player][0]
        self.game.advance_phase()
        with self.assertRaises(ValueError):
            self.game.attack(attacker, self.opponent)

        for _ in range(7):
            self.game.advance_phase()
        self.assertIs(self.game.turn_player, self.player)
        with self.assertRaises(ValueError):
            self.game.attack(attacker, self.opponent)
        self.game.advance_phase()
        self.assertEqual(self.game.attackers, [attacker])
        with self.assertRaises(ValueError):
            self.game.attack(attacker, self.player)
        self.game.attack(attacker, self.opponent)
        with self.assertRaises(ValueError):
            self.game.attack(attacker, self.opponent)
        self.assertEqual(self.opponent.current_hp, 15)

    def test_combat_removes_defeated_minion_and_can_end_game(self):
        first, second, unused, defender = (FootManMinion() for _ in range(4))
        for minion in (first, second, unused):
            self.game.gamefield.add_minion(self.player, minion)
        self.game.gamefield.add_minion(self.opponent, defender)
        defender.set_current_hp(first.strength)
        self.opponent.set_current_hp(second.strength)
        self.game.advance_phase()
        self.game.advance_phase()

        with self.assertRaises(ValueError):
            self.game.attack(defender, self.player)
        self.game.attack(first, defender)
        self.assertNotIn(defender, self.game.get_targets(self.player))
        self.assertEqual(first.current_hp, first.maxHp)
        self.game.attack(second, self.opponent)
        self.assertTrue(self.game.is_over)
        self.assertEqual(self.winners, [self.player])
        with self.assertRaises(ValueError):
            self.game.attack(unused, self.opponent)
