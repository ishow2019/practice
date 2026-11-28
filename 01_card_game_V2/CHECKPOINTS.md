# Meta IC6 Advanced Card Game - all four checkpoints

Reconstructed practice exercise, not Meta's private code. Reveal one stage at a time.

**Part 1 (0-12 min):** Fix `Game.valid_draw`. A draw must reference exactly three
**different physical card IDs currently visible**; sum ranks to 15. Rejecting
an invalid move must not change any part of game state. Start with:
`python -m unittest discover -s tests -p 'test_p1.py' -v`.

**Part 2 (12-25 min):** Implement `legal_triples` and `choose_triple`; return
a valid visible triple, else None. The game removes cards and refills back to
16 where the deck allows it. Verify card conservation and scoring.

**Part 3 (25-40 min):** Implement `play_game`, `benchmark`, and
`compare_strategies` with deterministic shuffles. Provide mean score,
perfect-clear fraction, standard deviation, and per-seed paired differences.
The candidate-reported 40% greedy score is ANECDOTAL, not a required metric.

**Part 4 (40-60 min):** Build an improved search strategy; prove at least one
small-game case against an exact oracle. Fix the naive `moves[:beam]` issue
by ordering candidates before truncating; avoid needless whole-Game copying;
cache repeated states. Benchmark against P3 greedy on IDENTICAL seeds.
The 90% anecdote is not a grading standard.

**Information policy to clarify FIRST:** Does strategy code know the exact
remaining-deck order? Our Part 4 REFERENCE uses perfect-information simulator
mode to validate planning and expose an empirical performance comparison.
Do not present that result as fair hidden-deck play. In a hidden-deck variant,
forecast with observable ranks and probabilistic rollouts instead.

**Run all tests:** `python -m unittest discover -s tests -v`
