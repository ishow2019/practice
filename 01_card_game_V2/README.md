# Meta IC6 Advanced Card Game Challenge - Full 4-Part Mock

**Includes:** Interviewer-style challenge PDF, solution companion PDF,
`starter/` (intentionally red), `reference/` (tested green), checkpoint notes,
benchmark runner, and reproducible Python unit tests.

The exercise is a newly authored reconstruction informed by the user-provided
InterviewDB description and earlier V3 workbook, not authentic Meta starter code.
The reported 40% and 90% full-clear rates depend on strategy/seed/rules;
**do not treat them as test thresholds.**

## Start the mock

1. Read only `Advanced_Card_Game_Challenge.pdf` and `CHECKPOINTS.md`.
2. Change directory to `starter/`. Python 3.10+; no third-party dependencies.
3. Run `python -m unittest discover -s tests -p 'test_p1.py' -v`
4. Fix P1, then advance to `test_p2.py`, `test_p3.py`, and `test_p4.py`.
5. After your 60-minute attempt, read the separate reference PDF and compare
   solutions. In `reference/`, run `python -m unittest discover -s tests -v`.
6. In `reference/`, run `python benchmark_cli.py --seeds 30 --depth 4 --beam 14`.

## Fairness and visibility

During normal play only the visible table and previously seen cards are known.
A full game-state `deepcopy` may reveal the *actual future shuffled deck*.
The reference lookahead uses **perfect-information simulator mode** on purpose
for deterministic evaluation of planning. That is not a fair player policy if
the deck is hidden. The solution guide separates these settings.

## APIs

- `game.Game.valid_draw(chosen_ids)` / `.draw(chosen_ids)`
- `strategy.legal_triples(table)` / `.choose_triple(table)`
- `simulation.play_game(seed, strategy)`, `.benchmark`, `.compare_strategies`
- `lookahead.choose_triple_lookahead(game, depth=4, beam=14)`
- `lookahead.exact_small_game_value(...)`

## Benchmarks (only from this reconstructed simulator)

The reference was measured on 30 fixed seeds using full future-deck access.
See the solution guide and run the CLI to verify; performance is not guaranteed
for other rules, seeds, or a hidden-deck game.
