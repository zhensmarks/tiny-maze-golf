from os import environ as E,listdir as D
i=E.get('MAKEFUN_INPUT_DIR','/input')
o=E.get('MAKEFUN_OUTPUT_DIR','/output')
n=D(i)[0];L=open(i+'/'+n).read().split('\n');A=[]
for _ in range(int(L.pop(0))):
 r,c=map(int,L.pop(0).split());w=c+2
 G=''.join('#'+L.pop(0)+'#'for _ in range(r))+'#'*w
 s=G.index('S');q=G.index('E');v={s:0};f={s}
 while f:
  f={y:v[x]+1for x in f for y in(x-1,x+1,x-w,x+w)if G[y]>'#'and y not in v};v|=f
 A+=[str(v.get(q,-1))]
open(o+'/'+n[:-2]+'out','w').write('\n'.join(A))
