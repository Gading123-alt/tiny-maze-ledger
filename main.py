import os
p='/input/'
n,=os.listdir(p)
a=open(p+n).read().split()[1:];o=''
while a:
 r=a[2:2+(R:=int(a[0]))];a=a[R+2:];w=len(r[0])+1
 h='#'*w;g=h+'#'.join(r)+h;e=g.find('E');v=f={g.find('S')};d=0
 while f and e not in f:
  f={y for x in f for y in(x-1,x+1,x-w,x+w)if g[y]!='#'}-v;v|=f;d+=1
 o+=f'{d if f else-1}\n'
open('/output/'+n[:-2]+'out','w').write(o)
