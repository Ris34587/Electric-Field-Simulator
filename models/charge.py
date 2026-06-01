from dataclasses import dataclass


@dataclass
class Charge:
    x: float #pos x  [m]
    y: float #pos y  [m]
    q: float #charge [C]