import unittest
from printer import PrintPath
from solver import SearchBFS, SearchWithWrapAndKeys

class TestMaze(unittest.TestCase):
    def test_p1_preserve_start_exit(self):
        self.assertEqual(PrintPath(['e.E'],[(0,0),(0,1),(0,2)]),['e*E'])

    def test_p2_shortest_route_and_unreachable(self):
        self.assertEqual(SearchBFS(['e.E']),[(0,0),(0,1),(0,2)])
        self.assertIsNone(SearchBFS(['e#E']))
        # Unreachable exit in a cyclic open region: finite termination is required.
        self.assertIsNone(SearchBFS(['e..#E','...##','.....']))

    def test_p3_wrap_required(self):
        grid=['e##','>#E']
        self.assertIsNone(SearchBFS(grid))
        path=SearchWithWrapAndKeys(grid)
        self.assertEqual(path,[(0,0),(1,0),(1,2)])

    def test_p4_key_required_and_revisit(self):
        grid=['eA.E','.###','a###']
        path=SearchWithWrapAndKeys(grid)
        self.assertIsNotNone(path)
        self.assertEqual(path[0],(0,0))
        self.assertEqual(path[-1],(0,3))
        self.assertIn((2,0),path)
        self.assertGreater(path.count((0,0)),1)

    def test_p4_no_key_for_door(self):
        self.assertIsNone(SearchWithWrapAndKeys(['eA.E']))

if __name__ == '__main__': unittest.main()
