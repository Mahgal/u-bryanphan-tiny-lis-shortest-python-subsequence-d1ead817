import os
from bisect import bisect_left as b
f=os.listdir('/input')[0]
g=iter(map(int,open('/input/'+f).read().split()))
o=[]
for _ in range(next(g)):
 d=[]
 for _ in range(next(g)):
  x=next(g);j=b(d,x)
  if j<len(d):d[j]=x
  else:d.append(x)
 o.append(str(len(d)))
open('/output/'+f[:-3]+'.out','w').write('\n'.join(o)+'\n')
