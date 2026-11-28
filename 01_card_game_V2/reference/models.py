"""36 physical cards: 4 suits x ranks 1..9."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Card:
    id: int
    rank: int
    suit: int

def standard_deck() -> list[Card]:
    return [Card(suit * 9 + rank - 1, rank, suit)
            for suit in range(4) for rank in range(1, 10)]
