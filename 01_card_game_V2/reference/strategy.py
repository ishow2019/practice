"""Correct baseline: physical IDs, not unique ranks."""
from itertools import combinations
from models import Card

def legal_triples(table: list[Card]) -> list[tuple[int, int, int]]:
    return sorted(tuple(sorted((a.id, b.id, c.id)))
                  for a, b, c in combinations(table, 3)
                  if a.rank + b.rank + c.rank == 15)

def choose_triple(table: list[Card]) -> tuple[int, int, int] | None:
    moves = legal_triples(table)
    return moves[0] if moves else None
