# Card Game: Sum-15: staged interviewer prompts

Work in a 60-minute block. Reveal one stage at a time; do not read the reference yet.
Suggested pacing: 0-8min inspect, 8-18min P1, 18-38min core, 38-53min extension, 53-60min verify.

**This mock does not impose a universal no-AI rule:** obey your actual interviewer; for self-practice try P1 manually.

## P1
Fix Game.valid_draw to check only distinct visible card IDs. Reject illegal moves without mutating state.

## P2
Implement legal_triples, choose_triple and correct table-refill behavior.

## P3
Use fixed seeds to measure average score and perfect-clear rate; never hardcode 40% or 90%.

## P4
Implement bounded lookahead with hypothetical state copies and explain its incompleteness.

## End-of-round debrief
- Which tests prove your fix?
- What complexity and space bound do you claim?
- What AI-generated idea did you verify or reject?
- Which constraints differ from candidate-reported variants?
