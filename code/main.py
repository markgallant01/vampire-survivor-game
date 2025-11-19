# pyright:strict

import os

import pygame as pg

import settings as st

class Game:
    def __init__(self):
        pg.init()
        self.window = pg.display.set_mode((st.WINDOW_WIDTH, st.WINDOW_HEIGHT))
        self.clock = pg.time.Clock()
        self.running = False
        self.all_sprites: pg.sprite.Group[pg.sprite.Sprite] = pg.sprite.Group()

    def load_resources(self):
        self.player_surface = pg.image.load(
            os.path.join('images', 'player', 'down', '0.png')).convert_alpha()

    def create_entities(self):
        self.player = Player(self.window, self.player_surface,
                             [self.all_sprites])

    def run(self):
        self.running = True
        while self.running:
            dt: float = self.clock.tick() / st.ONE_SECOND

            # poll events
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    self.running = False

            # fill screen
            self.window.fill('purple')

            # render
            print(self.all_sprites)
            self.all_sprites.update(dt)

            # update
            pg.display.update()

        self.quit()

    def quit(self):
        pg.quit()


class Player(pg.sprite.Sprite):
    def __init__(self, window_surface: pg.Surface,
                 sprite_surface: pg.Surface,
                 groups: list[pg.sprite.Group[pg.sprite.Sprite]]):
        super().__init__(groups)
        self.window_surface = window_surface
        self.image: pg.Surface = sprite_surface
        self.rect: pg.FRect = self.image.get_frect(center = st.WINDOW_CENTER)
        self.speed = 500
        self.direction = pg.Vector2()

    def update(self, dt: int):
        keys = pg.key.get_pressed()
        self.direction.y = keys[pg.K_d] - keys[pg.K_e]
        self.direction.x = keys[pg.K_f] - keys[pg.K_s]
        self.direction = (self.direction.normalize() 
                            if self.direction else self.direction)
        self.rect.center += self.direction * self.speed * dt
        self.window_surface.blit(self.image, self.rect)


game = Game()
game.load_resources()
game.create_entities()
game.run()

