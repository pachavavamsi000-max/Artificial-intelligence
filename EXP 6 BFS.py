g = {0:[1,2], 1:[0,3], 2:[0,4], 3:[1], 4:[2]}
q = [0]
v = []

while q:
    n = q.pop(0)
    if n not in v:
        print(n, end=" ")
        v.append(n)
        q += g[n]
