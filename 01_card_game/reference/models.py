from dataclasses import dataclass

@dataclass(frozen=True)
class Card:
    id: int
    rank: int
    suit: int


def standard_deck() -> list[Card]:
    """Four suits, ranks 1..9: 36 distinct physical cards."""
    return [Card(9 * suit + rank - 1, rank, suit)
            for suit in range(4) for rank in range(1, 10)]
