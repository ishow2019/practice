from models import Card

class Game:
    def __init__(self, cards: list[Card], table_size: int = 16):
        self.table_size = table_size
        self.deck = list(cards)
        self.table = []
        self.score = 0
        self._refill()

    def _refill(self):
        while self.deck and len(self.table) < self.table_size:
            self.table.append(self.deck.pop(0))

    # def valid_draw(self, chosen_ids):
    #     # P1 BUG: checks cards in *all available cards*, not current table.
    #     all_cards = {c.id: c for c in (self.table + self.deck)}
    #     if len(chosen_ids) != 3:
    #         return False
    #     return (all(cid in all_cards for cid in chosen_ids)
    #             and sum(all_cards[cid].rank for cid in chosen_ids) == 15)

    def valid_draw(self, chosen_ids):
        if len(chosen_ids) != 3:
            return False

        if len(set(chosen_ids)) != 3:
            return False

        table_cards = {card.id: card for card in self.table}

        if not all(card_id in table_cards for card_id in chosen_ids):
            return False

        return sum(table_cards[card_id].rank for card_id in chosen_ids) == 15

    def draw(self, chosen_ids):
        if not self.valid_draw(chosen_ids):
            return False
        chosen = set(chosen_ids)
        self.table = [c for c in self.table if c.id not in chosen]
        self.score += 15
        self._refill()
        return True
