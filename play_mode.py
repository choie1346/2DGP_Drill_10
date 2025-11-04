from pico2d import *

from boy import Boy
from bird import Bird
from grass import Grass
import game_world

import game_framework


boy = None
bird = None

def handle_events():
    global running

    event_list = get_events()
    for event in event_list:
        if event.type == SDL_QUIT:
            game_framework.quit()
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            game_framework.quit()
        else:
            boy.handle_event(event)

def init():
    global boy
    global bird
    global running

    running = True
    grass = Grass()
    game_world.add_object(grass, 0)

    boy = Boy()
    game_world.add_object(boy, 1)

    bird = [Bird() for i in range(10)]
    for b in bird:
        game_world.add_object(b, 1)

def update():
    game_world.update()
    # 강제로 delay 추가
    # delay(0.1)

def draw():
    clear_canvas()
    game_world.render()
    update_canvas()

def finish():
    game_world.clear()

def pause(): pass
def resume(): pass

