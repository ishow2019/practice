"""Part 4: rank-compressed lookahead, ordered branching and exact small-state oracle.

IMPORTANT: This is a PERFECT-INFORMATION SIMULATOR mode. It inspects game.deck
when predicting refills. Do NOT claim it is fair under a hidden-deck interview
contract. See docs for the fair-information variant discussion.
"""
from __future__ import annotations
from functools import lru_cache
from itertools import combinations_with_replacement
from strategy import legal_triples

# Unique rank triples are much fewer than physical-card triples.
RANK_TRIPLES = tuple((a,b,c) for a,b,c in combinations_with_replacement(range(1,10), 3)
                     if a + b + c == 15)


def _counts(ranks):
    """Return immutable counts for ranks 1 through 9.

    For example, ranks [1, 5, 5, 9] become
    (1, 0, 0, 0, 2, 0, 0, 0, 1). The tuple is hashable, so it can be used in
    memoized search-state keys.
    """
    x = [0] * 9
    for r in ranks:
        # Rank 1 belongs at index 0, rank 9 at index 8.
        x[r-1] += 1
    return tuple(x)


def _rank_moves(counts):
    """Return every sum-15 rank pattern available in ``counts``.

    This works with rank patterns instead of physical card IDs, avoiding
    duplicate search branches when several cards have the same rank.
    """
    ans = []
    for triple in RANK_TRIPLES:
        req = _counts(triple)
        # A pattern is playable only when every required rank is available.
        if all(counts[i] >= req[i] for i in range(9)):
            ans.append(triple)
    return ans


def _transition(counts, offset, triple, future, capacity):
    """Simulate removing ``triple`` and refilling from the future deck.

    ``offset`` records how many ranks in ``future`` have already been dealt.
    The returned state is ``(new_rank_counts, new_offset)``. No Game object is
    mutated, which makes this safe for exploring hypothetical moves.
    """
    # Remove the three selected ranks from the visible table.
    removed = _counts(triple)
    nxt = [counts[i] - removed[i] for i in range(9)]

    # Refill to table capacity, or take all remaining cards if the deck is low.
    required = capacity - sum(nxt)
    take = min(required, len(future) - offset)
    for r in future[offset:offset + take]:
        nxt[r - 1] += 1
    return (tuple(nxt), offset + take)


def exact_small_game_value(table_ranks, remaining_deck_ranks=(), capacity=None):
    """Independent brute-force small-game oracle; no rank-pattern search helpers.

    Enumerates distinct triple POSITIONS to cross-check the optimized solver.
    Intended only for small states because exact search grows exponentially.
    Returns the maximum number of successful moves possible from the state.
    """
    # Sorting makes states reached through different move orders share a cache
    # entry while still preserving duplicate physical ranks as separate values.
    from itertools import combinations
    visible = tuple(sorted(table_ranks))
    future = tuple(remaining_deck_ranks)
    if capacity is None:
        capacity = len(visible)

    @lru_cache(maxsize=None)
    def solve(table, offset):
        """Return the exact best continuation from one compact state."""
        best = 0
        for a, b, c in combinations(range(len(table)), 3):
            if table[a] + table[b] + table[c] != 15:
                continue

            # Remove the selected positions, then deterministically refill.
            selected = {a, b, c}
            keep = [rank for i, rank in enumerate(table) if i not in selected]
            take = min(capacity - len(keep), len(future) - offset)
            keep.extend(future[offset:offset + take])

            # Count this move and choose the continuation with the most moves.
            value = 1 + solve(tuple(sorted(keep)), offset + take)
            best = max(best, value)
        return best

    return solve(visible, 0)


def choose_triple_lookahead(game, depth=4, beam=14):
    """Choose a legal visible triple with bounded, memoized perfect-info search.

    Evaluates candidate rank patterns, orders branches by successor mobility,
    deduplicates rank-identical physical moves, memoizes states, then maps the
    chosen rank pattern back to physical IDs. This is NOT a proven globally
    optimal strategy for full games and does not guarantee beating greedy.
    """
    if depth < 1 or beam < 1:
        raise ValueError("depth and beam must be positive")

    # Start with real card-ID moves because the final answer must be accepted by
    # Game.draw(), even though recursive search will use rank-only states.
    physical_moves = legal_triples(game.table)
    if not physical_moves:
        return None
    visible_by_id = {c.id: c for c in game.table}

    # Physical moves with the same ranks have identical search outcomes. Keep
    # one deterministic representative ID tuple for each unique rank pattern.
    physical_by_ranks = {}
    for ids in physical_moves:
        pattern = tuple(sorted(visible_by_id[i].rank for i in ids))
        physical_by_ranks.setdefault(pattern, ids)

    # Compress the table into rank counts. ``future`` deliberately exposes the
    # exact deck order because this exercise uses perfect-information planning.
    counts = _counts(c.rank for c in game.table)
    future = tuple(c.rank for c in game.deck)
    cap = game.table_size

    @lru_cache(maxsize=None)
    def search(counts, offset, remaining):
        """Return (future turns, horizon mobility) for a compact game state."""
        patterns = _rank_moves(counts)
        if not patterns:
            return (0, 0)
        if not remaining:
            # At the depth limit, prefer states retaining more legal options.
            return (0, len(patterns))

        # Score every child by immediate successor mobility before pruning.
        # Negating mobility makes the normal ascending sort put larger values
        # first; the rank pattern supplies deterministic tie-breaking.
        ordered = []
        for triple in patterns:
            child_counts, child_offset = _transition(counts, offset, triple, future, cap)
            mobility = len(_rank_moves(child_counts))
            ordered.append((-mobility, triple, child_counts, child_offset))
        ordered.sort()  # real ranking before pruning, not arbitrary [:beam]

        # Explore at most ``beam`` ranked children. Tuple comparison maximizes
        # predicted turns first and horizon mobility second.
        best = (0, 0)
        for _neg_mobility, triple, child_counts, child_offset in ordered[:beam]:
            turns, future_flex = search(child_counts, child_offset, remaining - 1)
            candidate = (1 + turns, future_flex)
            if candidate > best:
                best = candidate
        return best

    # Evaluate every unique root rank pattern. The current move counts as one,
    # so recursive search receives depth - 1.
    choices = []
    for triple in sorted(physical_by_ranks):
        child_counts, child_offset = _transition(counts, 0, triple, future, cap)
        projected = search(child_counts, child_offset, depth - 1)
        choices.append(((1 + projected[0], projected[1]), triple))

    # Maximize (turns, mobility); if still tied, choose the smallest rank
    # pattern so repeated runs return the same physical move.
    best = max(v for v, triple in choices)
    winning_pattern = min(t for v, t in choices if v == best)
    return physical_by_ranks[winning_pattern]
