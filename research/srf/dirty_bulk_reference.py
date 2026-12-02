"""Independent local, high-kappa dirty-limit bulk field check (Delta_bulk=1).

Usadel homogeneous gap/current, then Maxwell first integral up to depairing.
At T/Tc=.103 the low-temperature Delta_bulk=1 assumption is adequate for this
screening reference. Not a finite-Gamma or finite-kappa error bound.
Kubo 2021: https://doi.org/10.1088/1361-6668/abdedd (T->0: Bsh/Bc0=.795).
"""
import numpy as np
import math,json,time,hashlib
from pathlib import Path

def local_dirty_bulk(frequencies=512,points=171,tr=.2*9.25/18):
    fac=2*tr*math.exp(.5772156649015329);omega=(np.arange(frequencies)+.5)*fac
    # Dimensionless alpha = pi^2 q^2 / (12 Gamma); Gamma cancels from the field integral.
    alpha=np.linspace(0,.34,points);gap=[];stiff=[]
    for a in alpha:
     lo,hi=1e-5,1.01
     for _ in range(32):
      d=(lo+hi)/2;tlo=np.zeros_like(omega);thi=np.full_like(omega,math.pi/2)
      for _ in range(35):
       th=(tlo+thi)/2;f=np.sin(th);g=np.cos(th)
       mask=omega*f+a*f*g-d*g>0;thi=np.where(mask,th,thi);tlo=np.where(mask,tlo,th)
      residual=fac*np.sum(d/np.hypot(omega,1.)-np.sin(th))
      if residual>0:hi=d
      else:lo=d
     gap.append(d);stiff.append(fac*np.sum(np.sin(th)**2))
    u=np.sqrt(12*alpha)/math.pi;j=-math.sqrt(6)*math.pi/6*u*np.array(stiff);idx=int(np.argmin(j))
    field=math.sqrt(-2*math.pi/math.sqrt(6)*np.sum((j[1:idx+1]+j[:idx])/2*np.diff(u[:idx+1])))
    return dict(temperature_over_tc=tr,bulk_gap=1.,frequencies=frequencies,alpha_points=points,
        critical_alpha=float(alpha[idx]),gap=float(gap[idx]),field_over_bc=field)

if __name__=='__main__':
    started=time.monotonic()
    results=[local_dirty_bulk(n,p) for n,p in [(256,171),(512,171),(512,341)]]
    print(json.dumps(dict(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        results=results,wall_seconds=time.monotonic()-started),indent=2))
