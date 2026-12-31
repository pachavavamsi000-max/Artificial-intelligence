g = {0:[1,2], 1:[0,3], 2:[0,4], 3:[1], 4:[2]}
v = []

def dfs(n):
    if n not in v:
        print(n, end=" ")
        v.append(n)
        for x in g[n]:
            dfs(x)

dfs(0)
