ALPHABET = 'abcdefghijklmnopqrstuvwxyz0123456789'
CHAR_BIT = {letter: 1 << i for i, letter in enumerate(ALPHABET)}


def to_mask(word: str):
    mask = 0
    for ch in word:
        if ch not in CHAR_BIT or (mask & CHAR_BIT[ch]):
            return None
        mask |= CHAR_BIT[ch]
    return mask


def valid_words(selected: list[str]) -> bool:
    seen = 0
    for word in selected:
        mask = to_mask(word)
        if mask is None or seen & mask:
            return False
        seen |= mask
    return True
