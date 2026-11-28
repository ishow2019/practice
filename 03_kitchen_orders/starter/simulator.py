from kitchen import Kitchen, assign_next

def run_shift(kitchen: Kitchen):
    """Run the kitchen by jumping between arrivals and job completions."""
    while True:
        # Step 1: Finish every assignment due now, releasing its dish, chef,
        # and station before attempting to schedule more work at this time.
        kitchen.complete_due()

        # Step 2: Greedily start all currently ready work that available chefs
        # and stations can support.
        assign_next(kitchen)

        # Step 3: Stop normally once every order has completed all its dishes.
        if all(order.is_complete() for order in kitchen.orders):
            break

        # Handle an immediate completion (for example, a zero-duration step)
        # at the same timestamp before looking for strictly future events.
        if any(job.finish <= kitchen.now for job in kitchen.active):
            continue

        # Step 4: Collect future times at which active assignments finish.
        next_events = [
            job.finish for job in kitchen.active
            if job.finish > kitchen.now
        ]

        # Step 5: Add future order arrivals so the clock can skip idle periods.
        next_events.extend(
            order.arrival for order in kitchen.orders
            if order.arrival > kitchen.now and not order.is_complete()
        )

        # Step 6: If no completion or arrival can change the state, the kitchen
        # is stalled (for example, it has pending work but no chefs). Stop rather
        # than looping forever.
        if not next_events:
            break

        # Step 7: Jump directly to the earliest meaningful future event.
        kitchen.now = min(next_events)

    # Step 8: Copy completion times into the report so callers cannot mutate the
    # kitchen's internal bookkeeping through the returned dictionary.
    finish_times = dict(kitchen.completed_at)

    # Step 9: Count only completed orders whose finish time met the deadline.
    on_time = sum(
        order.id in finish_times and finish_times[order.id] <= order.deadline
        for order in kitchen.orders
    )

    # Step 10: Report aggregate results and a copy of the assignment history.
    return {
        'completed': len(finish_times),
        'makespan': max(finish_times.values(), default=0.0),
        'assignments': list(kitchen.history),
        'finish_times': finish_times,
        'on_time': on_time,
    }
