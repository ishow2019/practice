from dataclasses import dataclass, field

@dataclass(frozen=True)
class Step:
    station: str
    minutes: float

@dataclass
class Dish:
    id: str
    steps: list[Step]
    completed_steps: int = 0
    running: bool = False

    def is_complete(self) -> bool:
        return self.completed_steps == len(self.steps)

@dataclass
class Order:
    id: str
    dishes: list[Dish]
    arrival: float = 0
    deadline: float = 60

    def is_complete(self) -> bool:
        # An order is complete only after every dish has finished all its steps.
        return all(d.is_complete() for d in self.dishes)

@dataclass
class Chef:
    id: str
    speeds: dict[str, float] = field(default_factory=dict)
    busy_until: float = 0

    def multiplier(self, station: str) -> float:
        value = self.speeds.get(station, 1.0)
        if value <= 0:
            raise ValueError('chef speed multiplier must be > 0')
        return value

@dataclass(frozen=True)
class Assignment:
    order_id: str
    dish_id: str
    step_index: int
    chef_id: str
    station: str
    start: float
    finish: float
