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
def move_right_1():
    pass
def move_up():
    pass
def move_back():
    pass
def move_down():
    pass
def move_right_2():
    pass
def move_rectangle():
    move_right_1()
    move_up()
    move_back()
    move_down()
    move_right_2()
    pass
def move_triangle():
    print("move_triangle")
    pass
def move_circle():
    print("move_circle")
    pass


while True:
    move_rectangle()
    move_triangle()
    move_circle()

    draw_character()

close_canvas()
