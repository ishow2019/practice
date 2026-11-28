from models import Assignment, Chef, Order

class Kitchen:
    def __init__(self, orders: list[Order], chefs: list[Chef]):
        self.orders=orders;self.chefs=chefs;self.now=0.0
        self.active=[];self.history=[];self.completed_at={}

    def complete_due(self):
        # Step 1: Collect every assignment that has finished by the current
        # simulation time. Using <= also handles time jumps and float durations.
        finished = [
            assignment for assignment in self.active
            if assignment.finish <= self.now
        ]

        # Step 2: Remove completed work from the active list. This releases its
        # station because station reservations are represented by active jobs.
        self.active = [
            assignment for assignment in self.active
            if assignment.finish > self.now
        ]

        # Step 3: Apply each finished assignment to its order and dish state.
        for assignment in finished:
            order = next(
                order for order in self.orders
                if order.id == assignment.order_id
            )
            dish = next(
                dish for dish in order.dishes
                if dish.id == assignment.dish_id
            )

            # Step 4: Advance the recipe and allow the dish's next step to run.
            dish.completed_steps += 1
            dish.running = False

            # Step 5: The chef becomes available naturally when busy_until is
            # no later than now, so its historical finish time need not be reset.

            # Step 6: Record the first time at which every dish in the order is
            # complete. setdefault prevents overwriting that original time.
            if order.is_complete():
                self.completed_at.setdefault(order.id, self.now)


def assign_next(kitchen: Kitchen) -> list[Assignment]:
    # Step 1: Track stations still occupied by assignments running after now.
    occupied_stations = {
        assignment.station for assignment in kitchen.active
        if assignment.finish > kitchen.now
    }

    # Step 2: Collect chefs whose existing work has finished by now.
    available_chefs = [
        chef for chef in kitchen.chefs
        if chef.busy_until <= kitchen.now
    ]

    # Step 3: Collect assignments started during this scheduling pass.
    started = []

    # Step 4: Visit orders and dishes in their stable input order so scheduling
    # decisions are deterministic when multiple tasks are simultaneously ready.
    for order in kitchen.orders:
        # Work cannot start before the order arrives, and completed orders need
        # no additional assignments.
        if order.arrival > kitchen.now or order.is_complete():
            continue

        for dish in order.dishes:
            # A completed dish has no next step. A running dish must finish its
            # current step before another recipe step can begin.
            if dish.is_complete() or dish.running:
                continue

            # Step 5: completed_steps identifies the next prerequisite-safe step.
            step_index = dish.completed_steps
            step = dish.steps[step_index]

            # Step 6: Only one assignment may use a station at a time.
            if step.station in occupied_stations:
                continue

            # No other work can start during this pass once all chefs are busy.
            if not available_chefs:
                return started

            # Step 7: Greedily choose the chef who finishes this step fastest;
            # ascending chef ID provides deterministic tie-breaking.
            chef = min(
                available_chefs,
                key=lambda candidate: (
                    step.minutes / candidate.multiplier(step.station),
                    candidate.id,
                ),
            )

            # Step 8: Apply the selected chef's speed multiplier to the duration.
            start = kitchen.now
            finish = start + step.minutes / chef.multiplier(step.station)
            assignment = Assignment(
                order.id,
                dish.id,
                step_index,
                chef.id,
                step.station,
                start,
                finish,
            )

            # Step 9: Reserve the chef, dish, and station immediately so later
            # iterations cannot double-book any of these resources.
            chef.busy_until = finish
            dish.running = True
            occupied_stations.add(step.station)
            available_chefs.remove(chef)

            # Step 10: Record the running assignment, permanent history, and
            # this call's return value.
            kitchen.active.append(assignment)
            kitchen.history.append(assignment)
            started.append(assignment)

    # Step 11: Return every assignment that began at kitchen.now.
    return started
