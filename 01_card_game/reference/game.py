from models import Card

class Game:
    """Deck order is fixed; cards refill from the front."""
    def __init__(self, cards: list[Card], table_size: int = 16):
        if table_size < 3:
            raise ValueError("table_size must be >= 3")
        ids = [c.id for c in cards]
        if len(ids) != len(set(ids)):
            raise ValueError("duplicate physical card IDs")
        self.table_size = table_size
        self.deck = list(cards)
        self.table: list[Card] = []
        self.score = 0
        self._refill()

    def _refill(self) -> None:
        while self.deck and len(self.table) < self.table_size:
            self.table.append(self.deck.pop(0))

    def valid_draw(self, chosen_ids: tuple[int, ...]) -> bool:
        if len(chosen_ids) != 3 or len(set(chosen_ids)) != 3:
            return False
        cards = {card.id: card for card in self.table}
        return all(cid in cards for cid in chosen_ids) and sum(
            cards[cid].rank for cid in chosen_ids) == 15

    def draw(self, chosen_ids: tuple[int, ...]) -> bool:
        if not self.valid_draw(chosen_ids):
            return False
        chosen = set(chosen_ids)
        self.table = [c for c in self.table if c.id not in chosen]
        self.score += 15
        self._refill()
        return True
