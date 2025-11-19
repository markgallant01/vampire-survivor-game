# pyright:strict

import pygame as pg

import player
import settings as st

class Game:
    def __init__(self):
        pg.init()
        pg.display.set_caption('Survivor')
        self.window = pg.display.set_mode((st.WINDOW_WIDTH, st.WINDOW_HEIGHT))

        self.clock = pg.time.Clock()
        self.running = True
        self.all_sprites: pg.sprite.Group[pg.sprite.Sprite] = pg.sprite.Group()

        self.player = player.Player(st.WINDOW_CENTER, [self.all_sprites])

    def run(self):
        while self.running:
            dt = self.clock.tick() / st.ONE_SECOND

            # poll events
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    self.running = False

            # fill screen
            self.window.fill('purple')

            # render
            self.all_sprites.update(dt)
            self.all_sprites.draw(self.window)

            # update
            pg.display.update()

        pg.quit()


if __name__ == '__main__':
    game = Game()
    game.load_resources()
    game.create_entities()
    game.run()

