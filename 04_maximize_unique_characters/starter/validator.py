ALPHABET = 'abcdefghijklmnopqrstuvwxyz0123456789'


def valid_words(selected: list[str]) -> bool:
    # P1 BUG: only checks nonempty union, not duplicates.
    combined = ''.join(selected)
    return len(set(combined)) > 0


def to_mask(word: str):
    raise NotImplementedError('P3: 36-bit lowercase/digit mask')
