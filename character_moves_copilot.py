from pico2d import *
import math
import time

open_canvas(800, 600)
grass = load_image('grass.png')
character = load_image('character.png')

# 사각형 경로 좌표
rect_points = [
    (50, 100),    # 좌하
    (750, 100),   # 우하
    (750, 500),   # 우상
    (50, 500)     # 좌상
]

# 원 경로 중심, 반지름
circle_center = (400, 300)
circle_radius = 200

# 삼각형 경로 좌표 (캔버스 중앙 기준, 적당한 크기)
triangle_points = [
    (400, 500),   # 위 꼭짓점
    (250, 200),   # 좌하 꼭짓점
    (550, 200)    # 우하 꼭짓점
]

mode = 'rect'  # 'rect', 'triangle', 'circle'
rect_index = 0
triangle_index = 0
x, y = rect_points[0]
circle_angle = 0

running = True
while running:
    clear_canvas()
    grass.draw_now(400, 30)

    if mode == 'rect':
        next_index = (rect_index + 1) % 4
        nx, ny = rect_points[next_index]
        dx = nx - x
        dy = ny - y
        dist = math.hypot(dx, dy)
        speed = 200  # 픽셀/초
        move_dist = speed * 0.01
        if dist <= move_dist:
            x, y = nx, ny
            rect_index = next_index
            # 사각형 한 바퀴 완료 시 삼각형 운동으로 전환
            if rect_index == 0:
                mode = 'triangle'
                triangle_index = 0
                x, y = triangle_points[0]
        else:
            x += dx / dist * move_dist
            y += dy / dist * move_dist
        character.draw_now(int(x), int(y))
    elif mode == 'triangle':
        next_index = (triangle_index + 1) % 3
        nx, ny = triangle_points[next_index]
        dx = nx - x
        dy = ny - y
        dist = math.hypot(dx, dy)
        speed = 200
        move_dist = speed * 0.01
        if dist <= move_dist:
            x, y = nx, ny
            triangle_index = next_index
            # 삼각형 한 바퀴 완료 시 원 운동으로 전환
            if triangle_index == 0:
                mode = 'circle'
                circle_angle = 0
        else:
            x += dx / dist * move_dist
            y += dy / dist * move_dist
        character.draw_now(int(x), int(y))
    else:
        # 원 운동
        speed = 2 * math.pi / 3.0  # 3초에 한 바퀴
        circle_angle += speed * 0.01
        cx = circle_center[0] + circle_radius * math.cos(circle_angle)
        cy = circle_center[1] + circle_radius * math.sin(circle_angle)
        character.draw_now(int(cx), int(cy))
        # 원 한 바퀴 완료 시 사각형 운동으로 전환
        if circle_angle >= 2 * math.pi:
            mode = 'rect'
            rect_index = 0
            x, y = rect_points[0]
            circle_angle = 0

    update_canvas()
    delay(0.01)
    for event in get_events():
        if event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            running = False

close_canvas()
