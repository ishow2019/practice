"""Part 2 TODO: use only visible distinct physical cards."""
from itertools import combinations


def legal_triples(table):
    return [
        tuple(card.id for card in triple)
        for triple in combinations(table, 3)
        if sum(card.rank for card in triple) == 15
    ]

def choose_triple(table):
    triples = legal_triples(table)
    return triples[0] if triples else None
