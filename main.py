import os
p='/input/'
n,=os.listdir(p)
a=open(p+n).read().split()[1:];o=''
while a:
 r=a[2:2+(R:=int(a[0]))];a=a[R+2:];w=len(r[0])+1
 h='#'*w;g=h+'#'.join(r)+h;e=g.find('E');v=f={g.find('S')};d=0
 while f and e not in f:
  f={x+d for x in f for d in(1,-1,w,-w)if g[x+d]!='#'}-v;v|=f;d+=1
 o+=f'{d if f else-1}\n'
open('/output/'+n[:-2]+'out','w').write(o)
