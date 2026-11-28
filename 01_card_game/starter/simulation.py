import random
from models import standard_deck
from game import Game
from strategy import choose_triple, choose_triple_lookahead


def play(seed: int, lookahead: bool = False) -> int:
    cards = standard_deck()
    random.Random(seed).shuffle(cards)
    game = Game(cards)
    while True:
        move = (choose_triple_lookahead(game) if lookahead
                else choose_triple(game.table))
        if move is None:
            return game.score
        assert game.draw(move)


def benchmark(seeds=range(10), lookahead=False):
    scores = [play(seed, lookahead=lookahead) for seed in seeds]
    return {"average": sum(scores) / len(scores),
            "perfect_rate": sum(s == 180 for s in scores) / len(scores),
            "scores": scores}

if __name__ == '__main__':
    print('Greedy:', benchmark())
    print('Lookahead:', benchmark(range(3), lookahead=True))
