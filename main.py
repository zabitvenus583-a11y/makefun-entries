from os import listdir as L
i=L('/input')[0]
s=open('/input/'+i).read().splitlines();o=[];p=1
for _ in range(int(s[0])):
 R,C=map(int,s[p].split());W=C+2
 g='#'*W+''.join('#'+r+'#' for r in s[p+1:p+R+1])+'#'*W;p+=R+1
 E=g.find('E');f={g.find('S')};v=set(f);c=0
 while f and E not in f:
  f={y for x in f for y in(x-1,x+1,x-W,x+W)if g[y]!='#'}-v;v|=f;c+=1
 o+=c if E in f else-1,
print(*o,sep='\n',file=open('/output/'+i[:-3]+'.out','w'))
