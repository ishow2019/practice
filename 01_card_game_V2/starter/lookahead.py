"""Part 4 TODO: make lookahead demonstrably better than naive greedy."""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement

from strategy import legal_triples


RANK_TRIPLES = tuple(
    (a, b, c)
    for a, b, c in combinations_with_replacement(range(1, 10), 3)
    if a + b + c == 15
)


def _counts(ranks):
    counts = [0] * 9
    for rank in ranks:
        counts[rank - 1] += 1
    return tuple(counts)


def _rank_moves(counts):
    moves = []
    for triple in RANK_TRIPLES:
        required = _counts(triple)
        if all(counts[i] >= required[i] for i in range(9)):
            moves.append(triple)
    return moves


def _transition(counts, offset, triple, future, capacity):
    removed = _counts(triple)
    next_counts = [counts[i] - removed[i] for i in range(9)]
    refill_count = min(capacity - sum(next_counts), len(future) - offset)
    for rank in future[offset:offset + refill_count]:
        next_counts[rank - 1] += 1
    return tuple(next_counts), offset + refill_count

def choose_triple_lookahead(game, depth=4, beam=14):
    if depth < 1 or beam < 1:
        raise ValueError("depth and beam must be positive")

    physical_moves = legal_triples(game.table)
    if not physical_moves:
        return None

    visible_by_id = {card.id: card for card in game.table}
    physical_by_ranks = {}
    for move in physical_moves:
        rank_pattern = tuple(sorted(visible_by_id[card_id].rank for card_id in move))
        physical_by_ranks.setdefault(rank_pattern, move)

    initial_counts = _counts(card.rank for card in game.table)
    future = tuple(card.rank for card in game.deck)
    capacity = game.table_size

    @lru_cache(maxsize=None)
    def search(counts, offset, remaining_depth):
        rank_moves = _rank_moves(counts)
        if not rank_moves:
            return 0, 0
        if remaining_depth == 0:
            return 0, len(rank_moves)

        ranked_children = []
        for rank_pattern in rank_moves:
            child_counts, child_offset = _transition(
                counts, offset, rank_pattern, future, capacity
            )
            mobility = len(_rank_moves(child_counts))
            ranked_children.append(
                (-mobility, rank_pattern, child_counts, child_offset)
            )
        ranked_children.sort()

        best = (0, 0)
        for _, _, child_counts, child_offset in ranked_children[:beam]:
            turns, future_mobility = search(
                child_counts, child_offset, remaining_depth - 1
            )
            best = max(best, (1 + turns, future_mobility))
        return best

    choices = []
    for rank_pattern in sorted(physical_by_ranks):
        child_counts, child_offset = _transition(
            initial_counts, 0, rank_pattern, future, capacity
        )
        future_value = search(child_counts, child_offset, depth - 1)
        choices.append(((1 + future_value[0], future_value[1]), rank_pattern))

    best_value = max(value for value, _ in choices)
    winning_pattern = min(
        rank_pattern for value, rank_pattern in choices if value == best_value
    )
    return physical_by_ranks[winning_pattern]

def exact_small_game_value(table_ranks, remaining_deck_ranks=(), capacity=None):
    visible = tuple(sorted(table_ranks))
    future = tuple(remaining_deck_ranks)
    if capacity is None:
        capacity = len(visible)

    @lru_cache(maxsize=None)
    def solve(table, offset):
        best = 0
        for indices in combinations(range(len(table)), 3):
            if sum(table[index] for index in indices) != 15:
                continue

            selected = set(indices)
            next_table = [
                rank for index, rank in enumerate(table) if index not in selected
            ]
            refill_count = min(
                capacity - len(next_table), len(future) - offset
            )
            next_table.extend(future[offset:offset + refill_count])
            value = 1 + solve(
                tuple(sorted(next_table)), offset + refill_count
            )
            best = max(best, value)
        return best

    return solve(visible, 0)
