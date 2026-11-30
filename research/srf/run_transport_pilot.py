"""Bounded independent clean nonlocal transport qualification; Python stdlib only."""
import json
import math
from pathlib import Path
import subprocess
import tempfile
import time


def simpson(function, n=4096):
    return (function(0) + function(1) + sum(
        (4 if i % 2 else 2) * function(i / n) for i in range(1, n))) / (3 * n)


def kernel(temperature_ratio, wave_number, frequencies=8192):
    """Independent azimuth-integrated spherical average, fixed Delta/Delta0=1."""
    t = temperature_ratio * math.exp(0.5772156649015329) / math.pi
    total = 0.0
    # Analytic angular integral; small-cancellation branch is its Taylor series.
    for n in range(frequencies):
        s = math.hypot((2*n+1)*math.pi*t, 1)
        u = math.pi*wave_number/(2*s)
        if abs(u) < .01:
            angular = sum(3*(-u*u)**j / ((2*j+1)*(2*j+3)) for j in range(5))
        else:
            angular = 1.5*((1+1/u**2)*math.atan(u)/u-1/u**2)
        total += angular/s**3
    return 2*math.pi*t*total


def zero_temperature_kernel(wave_number):
    c = math.pi*wave_number/2
    def integrand(mu):
        a = c*mu
        frequency_integral = math.asinh(a)/(a*math.hypot(1,a)) if a else 1
        return 1.5*(1-mu*mu)*frequency_integral
    return simpson(integrand)


def main():
    started = time.monotonic()
    results = {'model': 'fixed Delta/Delta0=1; T/Tc=0.2; periodic q*xi0=1; no Maxwell/gap/stability solve',
               'independent_kernel': kernel(.2,1),
               'local_kernel_T02': kernel(.2,0),
               'zero_temperature_kernel_q1': zero_temperature_kernel(1),
               'low_temperature_kernel_T002_q1': kernel(.02,1), 'runs': []}
    with tempfile.TemporaryDirectory(prefix='srf-transport-') as directory:
        binary = Path(directory)/'transport'
        subprocess.run(['gfortran','-O2','-Wall','-Wextra','-fcheck=all',
                        str(Path(__file__).with_name('transport_pilot.f90')),'-o',str(binary)],check=True)
        for nx,nmu,nphi,nw,amplitude in [(64,16,16,64,1e-4),(128,16,16,64,1e-4),
                (256,16,16,64,1e-4),(256,32,32,128,1e-4),(256,32,32,128,5e-5)]:
            begin = time.monotonic()
            completed = subprocess.run(['/usr/bin/time','-l',str(binary),str(nx),str(nmu),
                        str(nphi),str(nw),str(amplitude)],capture_output=True,text=True,check=True,timeout=45)
            values = {line.split('=')[0]:float(line.split('=')[1]) for line in completed.stdout.splitlines()}
            results['runs'].append(dict(nx=nx,nmu=nmu,nphi=nphi,nw=nw,amplitude=amplitude,
                wall_seconds=time.monotonic()-begin,values=values,resource_receipt=completed.stderr))
    results['total_wall_seconds']=time.monotonic()-started
    destination=Path(__file__).with_name('transport_pilot_results.json')
    destination.write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps(results,indent=2))


if __name__ == '__main__':
    main()
