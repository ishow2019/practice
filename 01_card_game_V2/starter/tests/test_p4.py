import copy
import unittest
from models import Card, standard_deck
from game import Game
from strategy import choose_triple, legal_triples
from simulation import play_game, benchmark, compare_strategies
from lookahead import choose_triple_lookahead, exact_small_game_value

class TestP4Optimization(unittest.TestCase):
    def test_strategy_legal_and_nonmutating(self):
        g = Game(standard_deck())
        before = copy.deepcopy(g.__dict__)
        move = choose_triple_lookahead(g, depth=3, beam=7)
        self.assertTrue(g.valid_draw(move))
        self.assertEqual(g.__dict__,before)

    def test_rank_oracle_small_no_deck(self):
        self.assertEqual(exact_small_game_value([1,5,9,1,1,1]), 1)
        self.assertEqual(exact_small_game_value([1,5,9,1,5,9]), 2)
        self.assertEqual(exact_small_game_value([1,1,1]), 0)

    def test_lookahead_achieves_small_state_optimum(self):
        # A small state with no refill: compare one selected move + exact continuation
        cards = [Card(i,r,i%4) for i,r in enumerate([1,2,3,4,5,6,7,8,9])]
        g = Game(cards, table_size=9)
        best = exact_small_game_value([c.rank for c in g.table])
        move = choose_triple_lookahead(g, depth=best+1, beam=14)
        self.assertTrue(g.draw(move))
        remaining = exact_small_game_value([c.rank for c in g.table])
        self.assertEqual(1+remaining,best)

    def test_no_move_returns_none(self):
        g = Game([Card(i,1,i) for i in range(3)], table_size=3)
        self.assertIsNone(choose_triple_lookahead(g))

    def test_lookahead_measurably_improves_fixed_seed_baseline(self):
        # Educational perfect-information simulator only; NOT a Meta pass target.
        report = compare_strategies(range(30),
            improved=lambda game: choose_triple_lookahead(game, depth=4, beam=14))
        self.assertGreater(report["improved"]["mean_score"],
                           report["baseline"]["mean_score"])
        self.assertGreater(report["improved_seeds"], 0)
