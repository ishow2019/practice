import copy
import unittest
from models import Card, standard_deck
from game import Game
from strategy import choose_triple, legal_triples
from simulation import play_game, benchmark, compare_strategies
from lookahead import choose_triple_lookahead, exact_small_game_value

class TestP1Validation(unittest.TestCase):
    def test_hidden_deck_cards_rejected_without_mutation(self):
        cards = [Card(i, rank, 0) for i, rank in enumerate([1,2,3,4,5,6])]
        g = Game(cards, table_size=3)
        before = copy.deepcopy(g.__dict__)
        self.assertFalse(g.draw((3,4,5)))
        self.assertEqual(g.__dict__, before)

    def test_repeated_id_rejected(self):
        g = Game([Card(i, 5, i) for i in range(3)], 3)
        self.assertFalse(g.draw((0,0,0)))
        self.assertTrue(g.draw((0,1,2)))
        self.assertEqual(g.score, 15)
        self.assertTrue(g.audit())

    def test_partial_move_invalid(self):
        g = Game(standard_deck())
        self.assertFalse(g.draw((0,1)))
        self.assertFalse(g.draw((0,1,2,3)))
