from collections import deque
q=deque([(3,3,1)]); v=set()

while q:
 m,c,b=q.popleft()
 if (m,c,b) in v: continue
 v.add((m,c,b)); print(m,c,b)
 if (m,c,b)==(0,0,0): break
 for x,y in [(1,0),(2,0),(0,1),(0,2),(1,1)]:
  a=m-x if b else m+x
  z=c-y if b else c+y
  if 0<=a<=3 and 0<=z<=3 and (a==0 or a>=z) and (a==3 or 3-a>=3-z):
   q.append((a,z,1-b))
