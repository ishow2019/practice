from itertools import combinations
from models import Card


def legal_triples(table: list[Card]) -> list[tuple[int, int, int]]:
    """Enumerate triples by physical ID; m<=16 in the mock."""
    return sorted(tuple(sorted((a.id, b.id, c.id)))
                  for a, b, c in combinations(table, 3)
                  if a.rank + b.rank + c.rank == 15)


def choose_triple(table: list[Card]):
    """Greedy: first legal triple; valid but not always optimal for full game."""
    options = legal_triples(table)
    return options[0] if options else None


def choose_triple_lookahead(game, depth: int = 3, beam: int = 14):
    """Depth-limited search over future deterministic table/deck states.

    Each potential move is simulated without modifying the original game.
    This is a heuristic, not a guarantee of globally optimal full-deck play.
    """
    options = legal_triples(game.table)
    if not options:
        return None
    def evaluate(table, deck, remaining):
        moves = legal_triples(table)
        if not moves or remaining == 0:
            return 0
        best = 0
        for move in moves[:beam]:
            keep = [c for c in table if c.id not in set(move)]
            supply = list(deck)
            while supply and len(keep) < game.table_size:
                keep.append(supply.pop(0))
            best = max(best, 1 + evaluate(keep, supply, remaining - 1))
        return best
    scored = []
    for move in options[:beam]:
        keep = [c for c in game.table if c.id not in set(move)]
        supply = list(game.deck)
        while supply and len(keep) < game.table_size:
            keep.append(supply.pop(0))
        scored.append((1 + evaluate(keep, supply, depth - 1), move))
    return min(scored, key=lambda pair: (-pair[0], pair[1]))[1]
