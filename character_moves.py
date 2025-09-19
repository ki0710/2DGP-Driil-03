from pico2d import *

open_canvas()

grass = load_image('grass.png')
character = load_image('character.png')


x = 400
y = 90

def draw_character():
    grass.draw_now(400, 30)
    character.draw_now(x, y)
    pass

while True:
    draw_character()

close_canvas()
