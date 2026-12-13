import os
e=os.getenv;i=e('MAKEFUN_INPUT_DIR','/input');o=e('MAKEFUN_OUTPUT_DIR','/output');f=os.listdir(i)[0]
a=open(i+'/'+f).read().split();p=1;r=''
for _ in range(int(a[0])):
 R,C=map(int,a[p:p+2]);p+=2;W=C+2
 g='#'*W+'#'+'##'.join(a[p:p+R])+'#'+'#'*W;p+=R
 q=v={g.find('S')};E=g.find('E');d=0
 while q:
  if E in q:break
  q={y for x in q for y in(x-1,x+1,x-W,x+W)if g[y]!='#'}-v;v|=q;d+=1
 else:d=-1
 r+=f'{d}\n'
open(o+'/'+f[:-3]+'.out','w').write(r)
