import unittest
from models import User
from recommender import valid_recommend, random_recommend, mutual_recommend, build_graph

class TestFriendRecs(unittest.TestCase):
    def setUp(self):
        self.users = [User(1,{2,3}), User(2,{1,4,5}),
                      User(3,{1,4}), User(4,{2,3}), User(5,{2}),
                      User(6,set())]
        self.user = self.users[0]

    def test_p1_reject_self_and_existing_friend(self):
        self.assertFalse(valid_recommend(self.user,[self.users[0]]))
        self.assertFalse(valid_recommend(self.user,[self.users[1]]))
        self.assertTrue(valid_recommend(self.user,[self.users[3]]))

    def test_p1_reject_duplicate(self):
        self.assertFalse(valid_recommend(self.user,[self.users[3],self.users[3]]))

    def test_p2_seeded_and_eligible(self):
        first = random_recommend(self.users,self.user,3,seed=11)
        second = random_recommend(self.users,self.user,3,seed=11)
        self.assertEqual([u.id for u in first],[u.id for u in second])
        self.assertEqual(len(first),3)
        self.assertTrue(valid_recommend(self.user,first))

    def test_p2_empty_or_excess_k(self):
        self.assertEqual(random_recommend(self.users,self.user,0),[])
        out = random_recommend(self.users,self.user,100,seed=1)
        self.assertEqual(sorted(u.id for u in out),[4,5,6])

    def test_p4_mutual_ranking(self):
        self.assertEqual([u.id for u in mutual_recommend(self.users,self.user,3)],
                         [4,5,6])
        self.assertEqual(mutual_recommend(self.users,self.user,0),[])

    def test_user_with_no_friends(self):
        isolated_user = self.users[5]
        recommendations = mutual_recommend(self.users, isolated_user, 3)

        # All candidates have zero mutual friends, so ascending ID breaks ties.
        self.assertEqual([u.id for u in recommendations], [1,2,3])
        self.assertTrue(valid_recommend(isolated_user, recommendations))
        self.assertNotIn(isolated_user.id, [u.id for u in recommendations])

    def test_p4_undirected_graph_duplicate_edges(self):
        people = build_graph([(1,2),(2,1),(2,3),(3,3)])
        graph = {u.id:u.friends for u in people}
        self.assertEqual(graph[1],{2})
        self.assertEqual(graph[3],{2})

if __name__ == '__main__': unittest.main()
