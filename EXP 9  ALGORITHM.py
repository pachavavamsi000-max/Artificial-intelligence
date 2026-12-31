g = {'A':{'B':1,'C':3}, 'B':{'D':2}, 'C':{'D':1}, 'D':{}}
h = {'A':3,'B':2,'C':1,'D':0}
q = [(3,'A')]
cost = {'A':0}

while q:
    q.sort()
    f,n = q.pop(0)
    if n == 'D':
        print("Cost:", cost[n])
        break
    for x,w in g[n].items():
        c = cost[n] + w
        if x not in cost or c < cost[x]:
            cost[x] = c
            q.append((c+h[x],x))
