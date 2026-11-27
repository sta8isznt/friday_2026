import pygame as pg
import sys

def check_user():
    """Check the input of the user"""
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()

def update_screen():
    """Renders objects to screen"""
    pg.draw.line(screen, "green", screen_rect.midtop, screen_rect.midbottom)

    pg.draw.ellipse(screen, "green", ball)
    # Refresh the screen graphics
    pg.display.update()

def update_ball_position():
    

# Initialize pygame graphics
pg.init()

screen = pg.display.set_mode((1000, 800))
pg.display.set_caption("Pong Game")
screen_rect = screen.get_rect()

clock = pg.time.Clock()

# Ball
ball = pg.Rect(0, 0, 30, 30)
ball.center = screen_rect.center
ball_speed_x = 6
ball_speed_y = 6
ball_direction_x = 1
ball_direction_y = 1

while True:
    check_user()
    update_screen()
    clock.tick(60)