import copy
import unittest
from models import Card, standard_deck
from game import Game
from strategy import choose_triple, legal_triples
from simulation import play_game, benchmark, compare_strategies
from lookahead import choose_triple_lookahead, exact_small_game_value

class TestP2Selection(unittest.TestCase):
    def test_triple_from_visible_physical_cards(self):
        cards = [Card(i, r, 0) for i,r in enumerate([1,5,9,2,4,7])]
        self.assertIn(choose_triple(cards), legal_triples(cards))
        self.assertEqual(sum(cards[i].rank for i in choose_triple(cards)),15)

    def test_no_available_move(self):
        self.assertIsNone(choose_triple([Card(i,1,i) for i in range(4)]))

    def test_table_refill_and_conservation(self):
        cards = [Card(i,r,0) for i,r in enumerate([1,5,9,2,4,7])]
        g = Game(cards,3)
        self.assertTrue(g.draw((0,1,2)))
        self.assertEqual([c.id for c in g.table], [3,4,5])
        self.assertTrue(g.audit())

    def test_rank_duplicates_distinct_cards(self):
        cards = [Card(i,5,i) for i in range(4)]
        self.assertEqual(len(legal_triples(cards)),4)  # C(4,3)
