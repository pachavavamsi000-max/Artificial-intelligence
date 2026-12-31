from collections import deque
q=deque([(0,0)]); v=set()

while q:
 a,b=q.popleft()
 if (a,b) in v: continue
 v.add((a,b)); print(a,b)
 if a==2 or b==2: break
 x=min(a,3-b); y=min(b,4-a)
 q.extend([(4,b),(a,3),(0,b),(a,0),(a-x,b+x),(a+y,b-y)])
