"""Part 3 TODO: implement reproducible full-game benchmarking."""
import random
from statistics import mean, pstdev

from game import Game
from models import standard_deck
from strategy import choose_triple

def play_game(seed, strategy=choose_triple, table_size=16):
    deck = standard_deck()
    random.Random(seed).shuffle(deck)
    game = Game(deck, table_size=table_size)

    for _ in range(len(deck) // 3):
        move = strategy(game.table) if strategy is choose_triple else strategy(game)
        if move is None:
            break
        if not game.draw(move):
            raise AssertionError(f"strategy returned illegal move {move}")
        if not game.audit():
            raise AssertionError("card-conservation invariant broken")
    else:
        if game.table or game.deck:
            raise AssertionError("more moves available than the deck permits")

    return game.score

def benchmark(seeds=range(30), strategy=choose_triple, table_size=16):
    seed_list = list(seeds)
    if not seed_list:
        raise ValueError("seeds must be non-empty")

    scores = [play_game(seed, strategy, table_size) for seed in seed_list]
    return {
        "seeds": seed_list,
        "scores": scores,
        "mean_score": mean(scores),
        "perfect_clear_rate": sum(score == 180 for score in scores) / len(scores),
        "stddev_score": pstdev(scores),
        "min_score": min(scores),
        "max_score": max(scores),
    }

def compare_strategies(seeds, baseline=choose_triple, improved=None):
    if improved is None:
        raise ValueError("provide improved strategy")

    seed_list = list(seeds)
    baseline_report = benchmark(seed_list, baseline)
    improved_report = benchmark(seed_list, improved)
    deltas = [
        improved_score - baseline_score
        for baseline_score, improved_score in zip(
            baseline_report["scores"], improved_report["scores"]
        )
    ]

    return {
        "baseline": baseline_report,
        "improved": improved_report,
        "mean_delta": mean(deltas),
        "improved_seeds": sum(delta > 0 for delta in deltas),
        "worse_seeds": sum(delta < 0 for delta in deltas),
        "same_seeds": sum(delta == 0 for delta in deltas),
    }
