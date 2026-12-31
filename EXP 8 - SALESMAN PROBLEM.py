from itertools import permutations

g = [[0,10,15,20],
     [10,0,35,25],
     [15,35,0,30],
     [20,25,30,0]]

p = permutations([1,2,3])
best = float('inf')

for x in p:
    path = (0,) + x + (0,)
    cost = sum(g[path[i]][path[i+1]] for i in range(4))
    if cost < best:
        best = cost
        ans = path

print("Path:", ans)
print("Cost:", best)
