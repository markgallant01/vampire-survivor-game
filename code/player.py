# pyright:strict

import os

import pygame as pg

class Player(pg.sprite.Sprite):
    def __init__(self, position: tuple[int,int],
                 groups: list[pg.sprite.Group[pg.sprite.Sprite]]):
        super().__init__(groups)
        self.image: pg.Surface = pg.image.load(
            os.path.join('image', 'player', 'down', '0.png')).convert_alpha()
        self.rect: pg.FRect = self.image.get_frect(center = position)

        # movement
        self.speed = 500
        self.direction = pg.Vector2()

    def update(self, dt: int):
        keys = pg.key.get_pressed()
        self.direction.x = int(keys[pg.K_f]) - int(keys[pg.K_s])
        self.direction.y = int(keys[pg.K_d]) - int(keys[pg.K_e])
        self.direction = (self.direction.normalize() 
                            if self.direction else self.direction)
        self.rect.center += self.direction * self.speed * dt

