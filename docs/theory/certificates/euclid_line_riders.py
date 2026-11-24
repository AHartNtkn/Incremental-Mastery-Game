"""Measure decision types in a Book I family of parallel/perpendicular riders.

Run with Python 3.10+ and no dependencies. Each problem gives a tree of
relations between distinct lines and asks for the relation of its endpoints.
"""

from collections import defaultdict, deque
from itertools import product


def givens(word):
    """Attach an irrelevant perpendicular line at each interior line."""
    length = len(word)
    edges = [(i, i + 1, bit) for i, bit in enumerate(word)]
    edges.extend((i, length + i, 1) for i in range(1, length))
    return edges


def prove(edges, start, goal):
    """Deduce relations from start. Return the productive decisions by traceback."""
    neighbors = defaultdict(list)
    for a, b, bit in edges:
        neighbors[a].append((b, bit))
        neighbors[b].append((a, bit))

    relation = {start: 0}  # equal direction, used only to seed the givens
    parent = {}
    queue = deque([start])
    while queue:
        a = queue.popleft()
        if a == goal:
            break
        for b, bit in neighbors[a]:
            if b in relation:
                continue
            relation[b] = relation[a] ^ bit
            parent[b] = (a, bit)
            queue.append(b)
    path = []
    b = goal
    while b != start:
        a, bit = parent[b]
        path.append((a, b, bit))
        b = a
    path.reverse()
    decisions = []
    for depth, (a, b, bit) in enumerate(path[1:], 2):
        predicates = tuple(sorted((relation[a], bit)))
        decisions.append((predicates, relation[b], depth))
    return path, decisions


def verify(edges, start, goal, path, decisions):
    """Replay a proof from its stated givens, independently checking the rule."""
    available = {(min(a, b), max(a, b), bit) for a, b, bit in edges}
    head, prior = start, None
    assert len(decisions) == len(path) - 1
    for depth, (a, b, bit) in enumerate(path, 1):
        assert a == head and (min(a, b), max(a, b), bit) in available
        if prior is None:
            prior = bit
        else:
            rule, result, reported_depth = decisions[depth - 2]
            assert rule == tuple(sorted((prior, bit))) and depth == reported_depth
            assert result == int(prior != bit)
            prior = result
        head = b
    assert head == goal
    return prior


def main():
    coarse, by_depth = set(), set()
    items = 0
    print("max_path items rule_types depth_specific_types")
    for length in range(2, 13):
        for word in product((0, 1), repeat=length):
            if word > word[::-1]:
                continue  # one representative under reversal
            edges = givens(word)
            path, decisions = prove(edges, 0, length)
            assert verify(edges, 0, length, path, decisions) == sum(word) % 2
            items += 1
            for rule, result, depth in decisions:
                coarse.add((rule, result))
                by_depth.add((rule, result, depth))
        print(length, items, len(coarse), len(by_depth))


if __name__ == "__main__":
    main()
