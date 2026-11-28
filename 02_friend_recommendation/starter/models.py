from dataclasses import dataclass, field

@dataclass
class User:
    id: int
    friends: set[int] = field(default_factory=set)
