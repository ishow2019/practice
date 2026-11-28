from copy import deepcopy
from itertools import combinations


def legal_triples(table):
    return [
        (first.id, second.id, third.id)
        for first, second, third in combinations(table, 3)
        if first.rank + second.rank + third.rank == 15
    ]


def choose_triple(table):
    moves = legal_triples(table)
    return moves[0] if moves else None


def choose_triple_lookahead(game, depth=3, beam=14):
    """Choose a legal move using a bounded search of hypothetical games.

    ``depth`` includes the move returned by this function. ``beam`` limits
    the number of legal moves explored at each state. When projected scores
    tie, prefer the branch with more legal moves available at the cutoff.
    """
    moves = legal_triples(game.table)
    if not moves:
        return None

    search_depth = max(1, depth)
    beam_width = max(1, beam)

    def evaluate(state, remaining_depth):
        state_moves = legal_triples(state.table)
        if not state_moves:
            return (0, 0)
        if remaining_depth == 0:
            return (0, len(state_moves))

        best_value = (0, 0)
        for move in state_moves[:beam_width]:
            hypothetical = deepcopy(state)
            hypothetical.draw(move)

            future_score, future_mobility = evaluate(
                hypothetical, remaining_depth - 1
            )
            gained_score = hypothetical.score - state.score
            value = (gained_score + future_score, future_mobility)
            if value > best_value:
                best_value = value

        return best_value

    best_move = moves[0]
    best_value = (-1, -1)
    for move in moves[:beam_width]:
        hypothetical = deepcopy(game)
        hypothetical.draw(move)

        future_score, future_mobility = evaluate(
            hypothetical, search_depth - 1
        )
        gained_score = hypothetical.score - game.score
        value = (gained_score + future_score, future_mobility)
        if value > best_value:
            best_move = move
            best_value = value

    return best_move
