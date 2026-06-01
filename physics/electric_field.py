import numpy as np
from numpy.typing import NDArray

from models.charge import Charge
from physics.constants import COULOMB_CONSTANT as k

def point_charge_field(
    charge: Charge,
    X: NDArray,
    Y: NDArray,
) -> tuple[NDArray, NDArray]:
    dx = X - charge.x # rx - rx' in vectorial axes form
    dy = Y - charge.y # ry - ry' in vectorial axes form
    
    r =np.sqrt(dx**2 + dy**2) # || r - r' || = r
    r = np.where(r < 1e-12, 1e-12, r)  #if r_sq < 1e-12 else still r
    n =(dx/r,dy/r) # unit vector, not sure about translation. In italian is: "versore".                      
    
    scalar_F = k * (charge.q * charge.q) / r**2
    Ex = scalar_F / charge.q    # E = F / q
    Ey = scalar_F / charge.q 
    return Ex * n[0], Ey * n[1]     # passing Ex and Ey in vectorial form using the unit vector


def total_field(
    charges: list[Charge],
    X: NDArray,
    Y: NDArray,
) -> tuple[NDArray, NDArray]:
    
    Ex_total = np.zeros_like(X, dtype=float)
    Ey_total = np.zeros_like(Y, dtype=float)

    for charge in charges:
        Ex, Ey = point_charge_field(charge, X, Y)
        Ex_total += Ex
        Ey_total += Ey

    return Ex_total, Ey_total


def field_magnitude(Ex: NDArray, Ey: NDArray) -> NDArray:
    return np.sqrt(Ex**2 + Ey**2)  # field module