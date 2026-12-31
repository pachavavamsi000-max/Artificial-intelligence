n=8
b=[-1]*n

def solve(r):
 if r==n: return True
 for c in range(n):
  if all(b[i]!=c and abs(b[i]-c)!=abs(i-r) for i in range(r)):
   b[r]=c
   if solve(r+1): return True
 return False

solve(0)
print(b)
