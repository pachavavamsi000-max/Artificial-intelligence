colors = ['Red','Green','Blue']
g = {'A':['B','C'], 'B':['A','C'], 'C':['A','B']}
result = {}

def solve(n):
    if n == len(g):
        return True
    x = list(g)[n]
    for c in colors:
        if all(result.get(y) != c for y in g[x]):
            result[x] = c
            if solve(n+1):
                return True
            del result[x]
    return False

solve(0)
print(result)
