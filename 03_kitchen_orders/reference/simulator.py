from kitchen import Kitchen, assign_next


def run_shift(kitchen: Kitchen):
    """Deterministic event simulator: arrivals and step completions."""
    steps=0
    while True:
        steps+=1
        if steps > 100000:
            raise RuntimeError('simulation stalled')
        kitchen.complete_due()
        if all(order.is_complete() for order in kitchen.orders):
            break
        assign_next(kitchen)
        next_finish=min((a.finish for a in kitchen.active),default=float('inf'))
        next_arrival=min((o.arrival for o in kitchen.orders
                          if o.arrival > kitchen.now and not o.is_complete()),
                         default=float('inf'))
        next_event=min(next_finish,next_arrival)
        if next_event == float('inf'):
            raise RuntimeError('unschedulable kitchen state')
        if next_event <= kitchen.now:
            raise RuntimeError('time must progress')
        kitchen.now=next_event
    kitchen.complete_due()
    on_time=sum(kitchen.completed_at[o.id] <= o.deadline for o in kitchen.orders)
    return {'completed':len(kitchen.completed_at),
            'on_time':on_time,
            'makespan':max(kitchen.completed_at.values(),default=0),
            'finish_times':dict(kitchen.completed_at),
            'assignments':list(kitchen.history)}
