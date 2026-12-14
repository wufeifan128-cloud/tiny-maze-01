import os
n=os.listdir('/input')[0]
a=iter(open('/input/'+n).read().split())
N=lambda:int(next(a))
o=open('/output/'+n[:-2]+'out','w')
for _ in[0]*N():
 r=N();c=N()
 g='#'.join(next(a)for _ in[0]*r)+'#'*-~c
 q=[g.find('S')];d={q[0]:0}
 for x in q:
  for y in x-1,x+1,x+~c,x-~c:
   if g[y]>'#'and y not in d:d[y]=d[x]+1;q+=y,
 print(d.get(g.find('E'),-1),file=o)
