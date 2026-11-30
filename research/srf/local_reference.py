"""Independent uniform-current large-kappa reference (not a stack solver)."""
import json,time
from stability import bulk_gap
import numpy as np,math
def calculate(tr=.2*9.25/18,angles=128,frequencies=256):
 started=time.monotonic();t=tr*math.exp(.5772156649015329)/math.pi
 mu,wt=np.polynomial.legendre.leggauss(angles);wt/=2
 om=((2*np.arange(frequencies)+1)*math.pi*t)[:,None];bulk=bulk_gap(tr)
 qs=np.linspace(0,.9,181);currents=[];gaps=[];previous=bulk
 for q in qs:
  w=om+1j*math.pi*mu*q/2
  def r(d):return float(2*math.pi*t*np.sum(d/np.sqrt(om[:,0]**2+bulk**2)-np.einsum('ij,j->i',(d/np.sqrt(w*w+d*d)).real,wt)))
  lo,hi=.01,previous*1.001
  for _ in range(35):
   mid=(lo+hi)/2
   if r(mid)>0:hi=mid
   else:lo=mid
  d=(lo+hi)/2;previous=d
  j=-2*math.pi*math.sqrt(6)*t*np.sum(np.einsum('ij,j->i',(w/np.sqrt(w*w+d*d)).imag,wt*mu))
  gaps.append(d);currents.append(float(j))
 idx=int(np.argmin(currents));integral=-np.trapz(currents[:idx+1],qs[:idx+1]);field=math.sqrt(2*math.pi/math.sqrt(6)*integral)
 return dict(ratio=tr,angles=angles,frequencies=frequencies,critical_q=float(qs[idx]),gap=gaps[idx],current=currents[idx],field_bc0=field,wall_seconds=time.monotonic()-started)

if __name__=="__main__":print(json.dumps(calculate(),indent=2))
