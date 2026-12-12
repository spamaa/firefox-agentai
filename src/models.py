from dataclasses import dataclass


@dataclass
class Region:
    left: int
    top: int
    width: int
    height: int