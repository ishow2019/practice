"""python benchmark_cli.py --seeds 30 --depth 4 --beam 14"""
import argparse
from simulation import compare_strategies
from lookahead import choose_triple_lookahead

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--seeds', type=int, default=30)
    parser.add_argument('--depth', type=int, default=4)
    parser.add_argument('--beam', type=int, default=14)
    args = parser.parse_args()
    if args.seeds <= 0:
        parser.error('--seeds must be positive')
    def improved(game):
        return choose_triple_lookahead(game, args.depth, args.beam)
    report = compare_strategies(range(args.seeds), improved=improved)
    for name in ('baseline', 'improved'):
        x = report[name]
        print(f"{name}: mean={x['mean_score']:.2f}, perfect={x['perfect_clear_rate']:.1%}, "
              f"stddev={x['stddev_score']:.2f}, min/max={x['min_score']}/{x['max_score']}")
    print(f"Paired mean delta: {report['mean_delta']:+.2f}; "
          f"better/worse/equal={report['improved_seeds']}/{report['worse_seeds']}/{report['same_seeds']}")

if __name__ == '__main__':
    main()
