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
    screen.fill("black")
    pg.draw.line(screen, "green", screen_rect.midtop, screen_rect.midbottom)

    pg.draw.ellipse(screen, "green", ball)
    # Refresh the screen graphics
    pg.display.update()

def update_ball_position():
    global ball_direction_x, ball_direction_y

    ball.x += ball_speed_x * ball_direction_x
    ball.y += ball_speed_y * ball_direction_y

    # Left and Right
    if ball.right >= screen_rect.right or ball.left <= screen_rect.left:
        ball_direction_x *= -1

    # Top and Bottom
    if ball.top <= screen_rect.top or ball.bottom >= screen_rect.bottom:
        ball_direction_y *= -1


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
    update_ball_position()
    update_screen()
    clock.tick(60)