from collections import deque

start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

q = deque([start])
visited = set()

while q:
    state = q.popleft()

    if state == goal:
        print("Goal Reached!")
        print(state[:3])
        print(state[3:6])
        print(state[6:])
        break

    if state in visited:
        continue

    visited.add(state)
    i = state.index(0)
    r, c = divmod(i, 3)

    for dr, dc in [(0,1), (0,-1), (1,0), (-1,0)]:
        nr, nc = r + dr, c + dc

        if 0 <= nr < 3 and 0 <= nc < 3:
            j = nr * 3 + nc
            new = list(state)
            new[i], new[j] = new[j], new[i]
            q.append(tuple(new))
else:
    print("No solution")