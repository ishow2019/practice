import random
from models import User


def valid_recommend(user: User, candidates: list[User]) -> bool:
    ids = [u.id for u in candidates]
    return (len(ids) == len(set(ids))
            and user.id not in ids
            and not (set(ids) & user.friends))


def _eligible(users: list[User], user: User) -> list[User]:
    return sorted((u for u in users
                   if u.id != user.id and u.id not in user.friends),
                  key=lambda u: u.id)


def random_recommend(users: list[User], user: User,
                     k: int, seed: int = 0) -> list[User]:
    if k <= 0:
        return []
    eligible = _eligible(users, user)
    return random.Random(seed).sample(eligible, min(k, len(eligible)))


def mutual_recommend(users: list[User], user: User,
                     k: int) -> list[User]:
    """Rank by number of mutual friends, then ascending ID."""
    if k <= 0:
        return []
    candidates = _eligible(users, user)
    candidates.sort(key=lambda u: (-len(user.friends & u.friends), u.id))
    return candidates[:k]


def build_graph(pairs: list[tuple[int, int]]) -> list[User]:
    """Example undirected graph builder, ignoring self loops / duplicates."""
    graph = {}
    for u, v in pairs:
        graph.setdefault(u, set()); graph.setdefault(v, set())
        if u != v:
            graph[u].add(v); graph[v].add(u)
    return [User(i, graph[i]) for i in sorted(graph)]
