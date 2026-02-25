"""
from dataclasses import dataclass

@dataclass
class Robot:
    x: int
    y: int
    punto_cardinal:str


@dataclass
class MarsRover:
    x: int
    y: int
    direction: str
"""


class Robot:
    x = 0
    y = 0
    punto_cardinal = "N"
    def __init__(self, x: int, y: int, punto_cardinal: str):
        self.x = x
        self.y = y
        self.punto_cardinal = punto_cardinal
    
