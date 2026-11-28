from validator import to_mask


def solve(words: list[str]) -> list[str]:
    """Exact iterative mask DP; worst-case exponential in distinct alphabet size.

    Deduplicates identical character masks (equivalent for max coverage).
    Avoids recursion-depth errors; does not guarantee speed for adversarial 36-bit data.
    """
    unique = {}
    for word in words:
        mask = to_mask(word)
        if mask is not None and mask not in unique:
            unique[mask] = word
    # mask -> tuple of chosen words. Empty word is harmless but ignored.
    states = {0: ()}
    best_mask = 0
    for mask, word in unique.items():
        if mask == 0:
            continue
        additions = {}
        for used, picks in tuple(states.items()):
            if used & mask:
                continue
            combined = used | mask
            if combined not in states and combined not in additions:
                additions[combined] = picks + (word,)
                if combined.bit_count() > best_mask.bit_count():
                    best_mask = combined
        states.update(additions)
        if best_mask.bit_count() == 36:
            break
    return list(states[best_mask])


def score(selected: list[str]) -> int:
    return len(''.join(selected))
