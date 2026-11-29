from fractions import Fraction as F
import json

def mm(a,b):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def add(a,b):return [[x+y for x,y in zip(ar,br)] for ar,br in zip(a,b)]
def scale(a,v):return [[x*v for x in row] for row in a]
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def transpose(a):return list(map(list,zip(*a)))
q=[[F(1)],[F(0)],[F(1)],[F(0)]];out=[]
for alpha in (F(1,10),F(7,10)):
 a=[[F(0),F(0),F(1,10),F(1,5)], [F(0),F(0),F(3,10),alpha],
    [F(1,10),F(2,5),F(0),F(0)], [F(1,5),F(1,10),F(0),F(0)]]
 u=mm(a,q);p=mm(transpose(q),a);w=1/(1-mm(transpose(q),u)[0][0]);c=scale(add(p,scale(transpose(q),-1)),w)
 b=add(eye(4),scale(mm(u,transpose(q)),w));e=add(a,mm(u,c));assert e==add(eye(4),scale(mm(b,add(eye(4),scale(a,-1))),-1))
 t=eye(4);ms=[]
 for first in (0,2):
  us=u[first:first+2];cs=[c[0][first:first+2]];m=1-mm(cs,us)[0][0];ms.append(m)
  ts=add(eye(2),scale(mm(us,cs),1/m))
  for i in range(2):
   for j in range(2):t[first+i][first+j]=ts[i][j]
 new=add(eye(4),scale(mm(t,add(eye(4),scale(e,-1))),-1))
 cross=[row[2:4] for row in a[:2]];h=mm([c[0][:2]],cross)
 l=scale(add(h,[c[0][2:4]]),1/ms[0]);formula=add(cross,mm(u[:2],l))
 assert formula==[row[2:4] for row in new[:2]]
 assert all(new[i][j]==0 for i in range(4) for j in range(4) if i//2==j//2)
 out.append(dict(alpha=str(alpha),u=u,p=p,c=c,h=h,m=ms,new_cross=formula))
assert out[0]['u']==out[1]['u'] and out[0]['p']==out[1]['p'] and out[0]['c']==out[1]['c'] and out[0]['m']==out[1]['m']
assert out[0]['h']!=out[1]['h'] and out[0]['new_cross']!=out[1]['new_cross']
print(json.dumps(out,default=str))
