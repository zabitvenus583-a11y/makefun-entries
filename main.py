from os import listdir as L
from bisect import bisect_left as b
i=L('/input')[0]
d=list(map(int,open('/input/'+i).read().split()));p=1;o=[]
for _ in range(d[0]):
 n=d[p];t=[]
 for x in d[p+1:p+n+1]:q=b(t,x);t[q:q+1]=x,
 p+=n+1;o+=len(t),
print(*o,sep='\n',file=open('/output/'+i[:-3]+'.out','w'))
