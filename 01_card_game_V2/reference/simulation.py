"""Part 3: candidate-owned full-game simulation and reproducible benchmarking."""
from __future__ import annotations
import random
from statistics import mean, pstdev
from models import standard_deck
from game import Game
from strategy import choose_triple


def play_game(seed: int, strategy=choose_triple, table_size: int = 16) -> int:
    deck = standard_deck()
    random.Random(seed).shuffle(deck)
    game = Game(deck, table_size=table_size)
    for _ in range(12):  # No more than 36 / 3 successful moves.
        move = strategy(game.table) if strategy is choose_triple else strategy(game)
        if move is None:
            break
        if not game.draw(move):
            raise AssertionError(f"strategy returned illegal move {move}")
        if not game.audit():
            raise AssertionError("card-conservation invariant broken")
    else:
        # After 12 moves, there cannot be another distinct legal move.
        if game.table or game.deck:
            raise AssertionError("more than 12 moves or cards not consumed")
    return game.score


def benchmark(seeds=range(30), strategy=choose_triple, table_size: int = 16) -> dict:
    seed_list = list(seeds)
    if not seed_list:
        raise ValueError("seeds must be non-empty")
    scores = [play_game(s, strategy, table_size) for s in seed_list]
    return {
        "seeds": seed_list,
        "scores": scores,
        "mean_score": mean(scores),
        "perfect_clear_rate": sum(x == 180 for x in scores) / len(scores),
        "stddev_score": pstdev(scores),
        "min_score": min(scores),
        "max_score": max(scores),
    }


def compare_strategies(seeds, baseline=choose_triple, improved=None) -> dict:
    if improved is None:
        raise ValueError("provide improved strategy")
    seeds = list(seeds)
    a, b = benchmark(seeds, baseline), benchmark(seeds, improved)
    paired = [y - x for x, y in zip(a["scores"], b["scores"])]
    return {
        "baseline": a, "improved": b,
        "mean_delta": mean(paired),
        "improved_seeds": sum(d > 0 for d in paired),
        "worse_seeds": sum(d < 0 for d in paired),
        "same_seeds": sum(d == 0 for d in paired),
    }
