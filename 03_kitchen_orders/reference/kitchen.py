from models import Assignment, Chef, Order

class Kitchen:
    def __init__(self, orders: list[Order], chefs: list[Chef]):
        self.orders = orders
        self.chefs = chefs
        self.now = 0.0
        self.active: list[Assignment] = []
        self.history: list[Assignment] = []
        self.completed_at: dict[str, float] = {}

    def complete_due(self):
        remaining=[]
        for assignment in self.active:
            if assignment.finish > self.now + 1e-10:
                remaining.append(assignment)
                continue
            order=next(o for o in self.orders if o.id==assignment.order_id)
            dish=next(d for d in order.dishes if d.id==assignment.dish_id)
            if not dish.running or dish.completed_steps != assignment.step_index:
                raise RuntimeError('completion violates recipe invariant')
            dish.running=False
            dish.completed_steps += 1
            self.history.append(assignment)
            if order.is_complete():
                self.completed_at[order.id]=self.now
        self.active=remaining


def assign_next(kitchen: Kitchen) -> list[Assignment]:
    """Dispatch ready steps by earliest order deadline, with fastest idle chef.

    Greedy heuristic; not a globally optimal flow-shop scheduler.
    Mutates kitchen.active and dish.running to reserve resources atomically.
    """
    active_stations={a.station for a in kitchen.active}
    busy_chefs={a.chef_id for a in kitchen.active}
    eligible=[]
    for order in kitchen.orders:
        if order.arrival > kitchen.now or order.is_complete():
            continue
        for dish in order.dishes:
            if dish.running or dish.is_complete():
                continue
            step=dish.steps[dish.completed_steps]
            if step.minutes <= 0:
                raise ValueError('step duration must be positive')
            eligible.append((order.deadline, order.id, dish.id, order, dish, step))
    eligible.sort(key=lambda item: item[:3])
    made=[]
    for _, _, _, order, dish, step in eligible:
        if step.station in active_stations:
            continue
        available=[c for c in kitchen.chefs if c.id not in busy_chefs
                   and c.busy_until <= kitchen.now + 1e-10]
        if not available:
            break
        chef=min(available,key=lambda c:(step.minutes / c.multiplier(step.station),c.id))
        duration=step.minutes/chef.multiplier(step.station)
        assignment=Assignment(order.id,dish.id,dish.completed_steps,chef.id,
                              step.station,kitchen.now,kitchen.now+duration)
        dish.running=True
        chef.busy_until=assignment.finish
        kitchen.active.append(assignment)
        made.append(assignment)
        active_stations.add(step.station)
        busy_chefs.add(chef.id)
    return made
