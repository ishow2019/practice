import unittest
from copy import deepcopy

from models import Card, standard_deck
from game import Game
from strategy import choose_triple, legal_triples, choose_triple_lookahead
from simulation import play

class TestCardGame(unittest.TestCase):
    def setUp(self):
        self.deck = standard_deck()

    def _lookahead_game(self):
        ranks = [8, 3, 4, 5, 9, 6, 3, 5, 1, 2, 2, 9]
        cards = [Card(i, rank, i % 4) for i, rank in enumerate(ranks)]
        return Game(cards, table_size=6)

    def test_p1_reject_deck_cards_not_on_table(self):
        # table contains first three rank 1,2,3; hidden deck has 4,5,6.
        cards = [Card(i, r, 0) for i, r in enumerate([1, 2, 3, 4, 5, 6])]
        game = Game(cards, table_size=3)
        before = (game.score, list(game.table), list(game.deck))
        self.assertFalse(game.draw((3, 4, 5)))  # 4+5+6=15 but not visible
        self.assertEqual((game.score, game.table, game.deck), before)

    def test_p1_reject_repeating_same_card(self):
        cards = [Card(i, 5, i) for i in range(3)]
        game = Game(cards, table_size=3)
        self.assertFalse(game.draw((0, 0, 0)))
        self.assertTrue(game.draw((0, 1, 2)))
        self.assertEqual(game.score, 15)

    def test_p2_legal_triple_is_current_and_sums_to_15(self):
        cards = [Card(i, r, 0) for i, r in enumerate([1, 5, 9, 2, 4, 7])]
        move = choose_triple(cards)
        self.assertIn(move, legal_triples(cards))
        self.assertEqual(sum(cards[i].rank for i in move), 15)

    def test_p2_no_legal_move(self):
        self.assertIsNone(choose_triple([Card(i, 1, 0) for i in range(4)]))

    def test_p2_refill_and_conservation(self):
        cards = [Card(i, r, 0) for i, r in enumerate([1, 5, 9, 2, 4, 7])]
        game = Game(cards, table_size=3)
        self.assertTrue(game.draw((0, 1, 2)))
        self.assertEqual([c.id for c in game.table], [3, 4, 5])
        self.assertEqual(len(game.deck), 0)
        self.assertEqual(game.score, 15)

    def test_p3_simulation_is_deterministic(self):
        self.assertEqual(play(7), play(7))
        self.assertTrue(0 <= play(7) <= 180)
        self.assertEqual(play(7) % 15, 0)

    def test_p4_lookahead_returns_legal_move_without_mutating(self):
        game = Game(self.deck)
        old = (list(game.table), list(game.deck), game.score)
        move = choose_triple_lookahead(game, depth=2)
        self.assertTrue(game.valid_draw(move))
        self.assertEqual((game.table, game.deck, game.score), old)

    def test_p4_returns_none_when_no_legal_move_exists(self):
        game = Game([Card(i, 1, 0) for i in range(4)], table_size=4)
        old = (list(game.table), list(game.deck), game.score)
        self.assertIsNone(choose_triple_lookahead(game))
        self.assertEqual((game.table, game.deck, game.score), old)

    def test_p4_lookahead_can_outperform_greedy(self):
        game = self._lookahead_game()
        greedy_move = choose_triple(game.table)
        lookahead_move = choose_triple_lookahead(game, depth=2)

        def final_score_after(first_move):
            hypothetical = deepcopy(game)
            self.assertTrue(hypothetical.draw(first_move))
            while True:
                move = choose_triple(hypothetical.table)
                if move is None:
                    return hypothetical.score
                self.assertTrue(hypothetical.draw(move))

        self.assertNotEqual(lookahead_move, greedy_move)
        self.assertGreater(
            final_score_after(lookahead_move),
            final_score_after(greedy_move),
        )

    def test_p4_depth_can_change_the_selected_move(self):
        game = self._lookahead_game()
        shallow_move = choose_triple_lookahead(game, depth=1)
        deeper_move = choose_triple_lookahead(game, depth=2)
        self.assertEqual(shallow_move, choose_triple(game.table))
        self.assertNotEqual(deeper_move, shallow_move)

    def test_p4_beam_one_considers_only_the_first_move(self):
        game = self._lookahead_game()
        self.assertEqual(
            choose_triple_lookahead(game, depth=3, beam=1),
            choose_triple(game.table),
        )

    def test_p4_deeper_search_does_not_mutate_game(self):
        game = self._lookahead_game()
        old = (list(game.table), list(game.deck), game.score)
        move = choose_triple_lookahead(game, depth=3, beam=4)
        self.assertTrue(game.valid_draw(move))
        self.assertEqual((game.table, game.deck, game.score), old)

if __name__ == '__main__': unittest.main()
