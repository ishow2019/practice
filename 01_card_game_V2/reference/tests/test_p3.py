import copy
import unittest
from models import Card, standard_deck
from game import Game
from strategy import choose_triple, legal_triples
from simulation import play_game, benchmark, compare_strategies
from lookahead import choose_triple_lookahead, exact_small_game_value

class TestP3Measurement(unittest.TestCase):
    def test_seed_reproducibility(self):
        self.assertEqual(play_game(91), play_game(91))

    def test_report_statistics_correct(self):
        report = benchmark(range(7))
        self.assertEqual(len(report['scores']),7)
        self.assertAlmostEqual(report['mean_score'],sum(report['scores'])/7)
        self.assertEqual(report['perfect_clear_rate'],
                         sum(x == 180 for x in report['scores'])/7)
        self.assertTrue(all(x % 15 == 0 and 0 <= x <= 180 for x in report['scores']))

    def test_paired_seed_comparison(self):
        result = compare_strategies(range(4), improved=lambda g: choose_triple(g.table))
        self.assertEqual(result['mean_delta'], 0)
        self.assertEqual(result['same_seeds'],4)
