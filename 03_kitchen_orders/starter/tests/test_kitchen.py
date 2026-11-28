import unittest
from models import Step,Dish,Order,Chef
from kitchen import Kitchen,assign_next
from simulator import run_shift

class TestKitchen(unittest.TestCase):
    def test_p1_all_dishes_not_any(self):
        order=Order('o',[Dish('done',[Step('PREP',1)],completed_steps=1),
                         Dish('pending',[Step('PLATE',1)])])
        self.assertFalse(order.is_complete())
        order.dishes[1].completed_steps=1
        self.assertTrue(order.is_complete())

    def test_p2_single_recipe_finishes_after_5(self):
        kitchen=Kitchen([Order('o',[Dish('d',[Step('PREP',4),Step('PLATE',1)])])],
                        [Chef('c')])
        report=run_shift(kitchen)
        self.assertEqual(report['completed'],1)
        self.assertEqual(report['makespan'],5)
        self.assertEqual(len(report['assignments']),2)

    def test_p2_one_grill_only_no_double_booking(self):
        dishes=[Dish('a',[Step('GRILL',4)]),Dish('b',[Step('GRILL',3)])]
        kitchen=Kitchen([Order('o',dishes)],[Chef('a'),Chef('b')])
        started=assign_next(kitchen)
        self.assertEqual(len(started),1)
        self.assertEqual(len(kitchen.active),1)
        self.assertTrue(sum(d.running for d in dishes)==1)
        report=run_shift(kitchen)
        self.assertEqual(report['makespan'],7)

    def test_p3_chef_specialization(self):
        kitchen=Kitchen([Order('o',[Dish('d',[Step('STOVE',8)])])],
                        [Chef('slow',{'STOVE':1}),Chef('fast',{'STOVE':2})])
        started=assign_next(kitchen)
        self.assertEqual(started[0].chef_id,'fast')
        self.assertEqual(started[0].finish,4)

    def test_p4_arrival_timing_and_deadline(self):
        orders=[Order('early',[Dish('a',[Step('PREP',3)])],arrival=0,deadline=3),
                Order('late',[Dish('b',[Step('PLATE',2)])],arrival=6,deadline=8)]
        report=run_shift(Kitchen(orders,[Chef('c')]))
        self.assertEqual(report['finish_times'],{'early':3.0,'late':8.0})
        self.assertEqual(report['on_time'],2)

    def test_p4_no_overlapping_chef_intervals(self):
        orders=[Order('o',[Dish('a',[Step('PREP',2)]),Dish('b',[Step('PLATE',4)])])]
        report=run_shift(Kitchen(orders,[Chef('only')]))
        jobs=report['assignments']
        for i,a in enumerate(jobs):
            for b in jobs[i+1:]:
                if a.chef_id==b.chef_id:
                    self.assertTrue(a.finish <= b.start or b.finish <= a.start)

if __name__ == '__main__': unittest.main()
