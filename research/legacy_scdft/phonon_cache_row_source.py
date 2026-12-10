"""Minimal registered row transformation; surrounding arithmetic stays identical."""
import hashlib

ROW_SHA='b31611438eab139c7c08cb1c8d951772a6bda28017206b377e6a83bde6aea465'


def cached_row(data):
    if hashlib.sha256(data).hexdigest()!=ROW_SHA:
        raise ValueError('Qualified row source differs')
    text=data.decode().replace('module selected_field_row','module cached_field_row')
    edits={
        '  use kinds, only: dp':'  use kinds, only: dp\n  use phonon_weight_cache, only: weight_cache,weight_pair',
        'subroutine evaluate_row(beta,':'subroutine evaluate_row(cache,beta,',
        '    real(dp),intent(in) :: beta,x,':'    type(weight_cache),intent(inout) :: cache\n    real(dp),intent(in) :: beta,x,',
        'xp,energy,chi,kernel,frequency':'xp,energy,chi,kernel,frequency,wz,wk',
        '          z=z-partner_d(j)*gg(mode,b,k)*Zweight(beta,abs(x),xp,frequency)':'          call weight_pair(cache,beta,abs(x),xp,frequency,wz,wk)\n          z=z-partner_d(j)*gg(mode,b,k)*wz',
        '          kernel=kernel+gg(mode,b,k)*Kweight(beta,abs(x),xp,frequency)':'          kernel=kernel+gg(mode,b,k)*wk',
    }
    for old,new in edits.items():
        if text.count(old)!=1:raise ValueError('Different registered row expression')
        text=text.replace(old,new)
    return text
