# Friend Recommendation: staged interviewer prompts

Work in a 60-minute block. Reveal one stage at a time; do not read the reference yet.
Suggested pacing: 0-8min inspect, 8-18min P1, 18-38min core, 38-53min extension, 53-60min verify.

**This mock does not impose a universal no-AI rule:** obey your actual interviewer; for self-practice try P1 manually.

## P1
Fix valid_recommend so neither the target nor direct friends are eligible.

## P2
Implement seeded random_recommend from eligible candidates.

## P3
Audit feature availability: only id and friends exist; reject invented demographics.

## P4
Implement mutual-friend ranking, deterministic ties and tests including duplicate undirected edges.

## End-of-round debrief
- Which tests prove your fix?
- What complexity and space bound do you claim?
- What AI-generated idea did you verify or reject?
- Which constraints differ from candidate-reported variants?
