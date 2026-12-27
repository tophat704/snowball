import pygame
from circleshape import CircleShape
from constants import PLAYER_RADIUS

#Player object
class Player(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x,y, PLAYER_RADIUS)
        self.rotation = 0.0