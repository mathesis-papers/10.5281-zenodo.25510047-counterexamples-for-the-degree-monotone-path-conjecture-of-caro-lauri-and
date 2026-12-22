from collections import Counter
from itertools import combinations


def main():
    sizes = (3, 4, 5, 6, 7, 7, 8, 9)
    parts = tuple(tuple((index, label) for label in range(1, size + 1))
                  for index, size in enumerate(sizes))
    vertices = sum(parts, ())
    part_a, part_b, part_c = parts[-3:]
    removed = tuple(zip(part_a[:3], part_b[:3]))
    removed += tuple(zip(part_a[3:], part_c[:4]))
    removed += tuple(zip(part_b[3:], part_c[4:]))
    assert Counter(sum(removed, ())) == Counter(part_a + part_b + part_c)
    edges = {(left, right) for left, right in combinations(vertices, 2) if left[0] != right[0]}
    edges.difference_update(removed)
    neighbors = {vertex: set() for vertex in vertices}
    for left, right in edges:
        neighbors[left].add(right)
        neighbors[right].add(left)
    degrees = {vertex: len(neighbors[vertex]) for vertex in vertices}
    first = vertices[0]
    reached = {first}
    pending = [first]
    while pending:
        current = pending.pop()
        new = neighbors[current] - reached
        reached.update(new)
        pending.extend(new)
    assert len(vertices) == len(reached) == 49 and len(edges) == 1024
    assert Counter(degrees.values()) == dict(zip(range(46, 38, -1), sizes))
    assert all(degrees[left] != degrees[right] for left, right in edges)
    longest = {}
    for vertex in sorted(vertices, key=degrees.get):
        lower = (longest[other] for other in neighbors[vertex] if degrees[other] < degrees[vertex])
        longest[vertex] = 1 + max(lower, default=0)
    assert max(longest.values()) == 8
    transversal = tuple(part[0] for part in parts[:5]) + (part_a[0], part_b[3], part_c[0])
    assert all(right in neighbors[left] and degrees[left] > degrees[right]
               for left, right in zip(transversal, transversal[1:]))

    def score(sizes):
        return sum(size * size for size in sizes)

    tuples = [prefix + (49 - sum(prefix),) for prefix in combinations(range(1, 21), 7)
              if sum(prefix) + prefix[-1] < 49]
    best = min(map(score, tuples))
    attainers = [sizes for sizes in tuples if score(sizes) == best]
    assert len(tuples) == 89 and best == 359
    assert attainers == [(2, 3, 4, 6, 7, 8, 9, 10)]
    edge_score = (49 * 49 - best) // 2
    assert edge_score == sum(left * right for left, right in combinations(attainers[0], 2)) == 1021
    print(f'Graph order {len(vertices)}, edges {len(edges)}, maximum degree-monotone path order {max(longest.values())}.')
    print(f'{len(tuples)} increasing positive eight-tuples of sum 49, minimum square sum {best}, benchmark {edge_score}.')
    print(f'Unique minimizing tuple: {attainers[0]}.')


if __name__ == '__main__':
    main()
