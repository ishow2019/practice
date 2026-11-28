"""Deterministic refill engine. See README for information policy."""
from models import Card

class Game:
    def __init__(self, cards: list[Card], table_size: int = 16):
        if table_size < 3:
            raise ValueError("table_size must be >= 3")
        if len({c.id for c in cards}) != len(cards):
            raise ValueError("duplicate physical card IDs")
        if any(not 1 <= c.rank <= 9 for c in cards):
            raise ValueError("ranks must be 1..9")
        self.table_size = table_size
        self.deck = list(cards)
        self.table: list[Card] = []
        self.discarded: list[Card] = []
        self.score = 0
        self.total_cards = len(cards)
        self._refill()

    def _refill(self) -> None:
        while self.deck and len(self.table) < self.table_size:
            self.table.append(self.deck.pop(0))

    def valid_draw(self, chosen_ids: tuple[int, ...]) -> bool:
        if len(chosen_ids) != 3 or len(set(chosen_ids)) != 3:
            return False
        visible = {c.id: c for c in self.table}
        return all(cid in visible for cid in chosen_ids) and sum(
            visible[cid].rank for cid in chosen_ids) == 15

    def draw(self, chosen_ids: tuple[int, ...]) -> bool:
        if not self.valid_draw(chosen_ids):
            return False
        ids = set(chosen_ids)
        removed = [c for c in self.table if c.id in ids]
        self.discarded.extend(removed)
        self.table = [c for c in self.table if c.id not in ids]
        self.score += 15
        self._refill()
        return True

    def audit(self) -> bool:
        physical = self.table + self.deck + self.discarded
        return (len(physical) == self.total_cards and
                len({c.id for c in physical}) == self.total_cards and
                self.score == 5 * len(self.discarded) and
                len(self.table) <= self.table_size)
