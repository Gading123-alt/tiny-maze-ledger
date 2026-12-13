from glob import*
f,=glob('/input/*');L=open(f).read().split();p=L.pop;o='';p(0)
while L:
 r,c=int(p(0)),int(p(0))+2;g=L[:r];L[:r]=[]
 s=[*('##'.join(g)+c*'#')];e=s.index('E');q=s.index('S'),;a=-1;d=0
 while q:
  if e in q:a=d;break
  q=[y for x in q for n in(1,-1,c,-c)if s[y:=x+n]!='#'and not s.__setitem__(y,'#')];d+=1
 o+=f'{a}\n'
open('/output'+f[6:-2]+'out','w').write(o)