from collections import deque

start = (3, 3, 0)
goal = (0, 0, 1)

moves = [(1,0), (2,0), (0,1), (0,2), (1,1)]

q = deque([(start, [])])
visited = set()

while q:
    state, path = q.popleft()

    if state == goal:
        print("Solution:")
        for s in path + [state]:
            print(s)
        break

    if state in visited:
        continue

    visited.add(state)

    m, c, boat = state

    for x, y in moves:
        if boat == 0:
            nm, nc, nb = m-x, c-y, 1
        else:
            nm, nc, nb = m+x, c+y, 0

        if 0 <= nm <= 3 and 0 <= nc <= 3:
            if (nm == 0 or nm >= nc) and (nm == 3 or 3-nm >= 3-nc):
                new = (nm, nc, nb)

                if new not in visited:
                    q.append((new, path + [state]))
else:
    print("No solution")