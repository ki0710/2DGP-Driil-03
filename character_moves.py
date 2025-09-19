from pico2d import *
import math

open_canvas()

grass = load_image('grass.png')
character = load_image('character.png')

def draw_image(x, y):
    clear_canvas_now()
    grass.draw_now(400, 30)
    character.draw_now(x, y)
    delay(0.01)
    pass

def move_right_1():
    for x in range(400, 780, 5):
        draw_image(x, 90)
    pass
def move_up():
    for y in range(90, 550, 5):
        draw_image(780, y)
    pass
def move_back():
    for x in range(780, 20, -5):
        draw_image(x, 550)
    pass
def move_down():
    for y in range(550, 90, -5):
        draw_image(20, y)
    pass
def move_right_2():
    for x in range(20, 400, 5):
        draw_image(x, 90)
    pass
def move_up_diagonal():
    for x in range(780, 400, -5):
        y = 90 + (550 - 90) * (780 - x) / (780 - 400)
        draw_image(x, y)
    pass
def move_down_diagonal():
    for x in range(400, 20, -5):
        y = 550 - (550 - 90) * (400 - x) / (400 - 20)
        draw_image(x, y)
    pass

def move_rectangle():
    move_right_1()
    move_up()
    move_back()
    move_down()
    move_right_2()
    pass

def move_triangle():
    move_right_1()
    move_up_diagonal()
    move_down_diagonal()
    move_right_2()
    pass

def move_circle():
    for angle in range(0, 360, 2):
        x = 400 + 210 * math.sin(angle / 360 * 2 * math.pi)
        y = 300 + 210 * math.cos(angle / 360 * 2 * math.pi)
        draw_image(x, y)
    pass

while True:
    move_rectangle()
    move_triangle()
    move_circle()

close_canvas()