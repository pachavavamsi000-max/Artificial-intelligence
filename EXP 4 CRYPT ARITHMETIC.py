from itertools import permutations

for p in permutations(range(10),8):
 d=dict(zip("SENDMORY",p))
 s=d['S']*1000+d['E']*100+d['N']*10+d['D']
 m=d['M']*1000+d['O']*100+d['R']*10+d['E']
 n=d['M']*10000+d['O']*1000+d['N']*100+d['E']*10+d['Y']
 if d['S'] and d['M'] and s+m==n:
  print(s,m,n); break
