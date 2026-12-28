from collections import deque

jug1 = 4
jug2 = 3
target = 2

q = deque([(0, 0)])
visited = set()

while q:
    a, b = q.popleft()

    if (a, b) in visited:
        continue

    visited.add((a, b))
    print(a, b)

    if a == target or b == target:
        print("Target Reached")
        break

    states = [
        (jug1, b),
        (a, jug2),
        (0, b),
        (a, 0),
        (a-min(a, jug2-b), b+min(a, jug2-b)),
        (a+min(b, jug1-a), b-min(b, jug1-a))
    ]

    for s in states:
        if s not in visited:
            q.append(s)