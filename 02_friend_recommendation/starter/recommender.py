import random
from models import User


def valid_recommend(user: User, candidates: list[User]) -> bool:
    # Compare candidates by ID so duplicate User objects with the same ID are
    # treated as the same person.
    ids = [u.id for u in candidates]
    candidate_ids = set(ids)

    # A valid list has unique candidates and includes neither the target user
    # nor anyone who is already their direct friend.
    return (len(ids) == len(candidate_ids)
            and user.id not in candidate_ids
            and candidate_ids.isdisjoint(user.friends))


def random_recommend(users: list[User], user: User,
                     k: int, seed: int = 0) -> list[User]:
    # Step 1: A non-positive request has no recommendations to return.
    if k <= 0:
        return []

    # Step 2: Exclude the target user and everyone already in their friend set.
    eligible = [
        candidate for candidate in users
        if candidate.id != user.id and candidate.id not in user.friends
    ]

    # Step 3: Establish a stable input order before applying seeded randomness.
    eligible.sort(key=lambda candidate: candidate.id)

    # Step 4: Never request more results than the eligible pool contains.
    sample_size = min(k, len(eligible))

    # Step 5: Use a local generator for reproducible sampling without changing
    # the process-wide random state. sample() also prevents duplicate choices.
    rng = random.Random(seed)
    return rng.sample(eligible, sample_size)


def mutual_recommend(users: list[User], user: User,
                     k: int) -> list[User]:
    # Step 1: A non-positive request has no recommendations to return.
    if k <= 0:
        return []

    # Step 2: Exclude the target user and everyone already in their friend set.
    candidates = [
        candidate for candidate in users
        if candidate.id != user.id and candidate.id not in user.friends
    ]

    # Steps 3 and 4: Score candidates by the size of the friend-set
    # intersection. Rank higher scores first and use ascending ID for ties.
    candidates.sort(
        key=lambda candidate: (
            -len(user.friends & candidate.friends),
            candidate.id,
        )
    )

    # Step 5: Return at most the requested number of ranked candidates.
    return candidates[:k]


def build_graph(pairs: list[tuple[int, int]]) -> list[User]:
    # Step 1: Map every user ID to the set of their direct friend IDs.
    graph: dict[int, set[int]] = {}

    # Step 2: Process every possible friendship in the input.
    for user_id, friend_id in pairs:
        # Step 3: Register both users before checking for a self-loop so an
        # isolated user represented by (id, id) is still included in the graph.
        graph.setdefault(user_id, set())
        graph.setdefault(friend_id, set())

        # Step 4: Keep the user, but do not create a friendship with themselves.
        if user_id == friend_id:
            continue

        # Step 5: Friendship is undirected, so store the edge in both directions.
        # Sets automatically ignore repeated and reversed duplicate edges.
        graph[user_id].add(friend_id)
        graph[friend_id].add(user_id)

    # Step 6: Convert the adjacency list into User objects in deterministic
    # ascending-ID order.
    return [User(user_id, graph[user_id]) for user_id in sorted(graph)]
