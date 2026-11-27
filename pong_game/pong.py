import pygame as pg
import sys

def check_user():
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()

def update_screen():
    pg.draw.line(screen, "green", screen_rect.midtop, screen_rect.midbottom)
    # Refresh the screen graphics
    pg.display.update()

# Initialize pygame graphics
pg.init()

screen = pg.display.set_mode((1000, 800))
pg.display.set_caption("Pong Game")
screen_rect = screen.get_rect()

clock = pg.time.Clock()

while True:
    check_user()
    update_screen()
    clock.tick(60)
