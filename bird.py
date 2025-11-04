from pico2d import *
from state_machine import StateMachine
import game_framework
from random import randint

# bird speed
PIXEL_PER_METER = (10.0 / 0.3) # 10 pixel 30 cm
FLY_SPEED_KMPH = 20.0 # Km / Hour
FLY_SPEED_MPM = (FLY_SPEED_KMPH * 1000.0 / 60.0)
FLY_SPEED_MPS = (FLY_SPEED_MPM / 60.0)
FLY_SPEED_PPS = (FLY_SPEED_MPS * PIXEL_PER_METER)

# bird action speed
TIME_PER_ACTION = 0.3
ACTION_PER_TIME = 1.0 / TIME_PER_ACTION
FRAMES_PER_ACTION_X = 5


class Bird:
    def __init__(self):
        self.x = randint(100, 900)
        self.y = randint(300, 500)
        self.image = load_image('bird_animation.png')
        self.frame_x = 0
        self.frame_y = 2
        self.dir = randint(0, 1)
        if self.dir == 0:
            self.dir = -1
        else:
            self.dir = 1
        self.prev_frame = 0


    def update(self):
        self.frame_x = (self.frame_x + FRAMES_PER_ACTION_X * ACTION_PER_TIME * game_framework.frame_time) % 5

        if self.frame_x < self.prev_frame:
            self.frame_y = (self.frame_y - 1) % 3

        if int(self.frame_x) == 4 and self.frame_y == 0:
            self.frame_x, self.frame_y = 0, 2

        self.prev_frame = self.frame_x

        self.x += self.dir * FLY_SPEED_PPS * game_framework.frame_time

        if self.x >= 960:
            self.dir = -1

        if self.x <= 40:
            self.dir = 1
        #self.state_machine.update()



    def draw(self):
        if self.dir == 1:
            self.image.clip_composite_draw(int(self.frame_x) * 180, self.frame_y * 170, 180, 170, 0, '', self.x, self.y, 80, 80)
        else:
            self.image.clip_composite_draw(int(self.frame_x) * 180, self.frame_y * 170, 180, 170, 0, 'h', self.x, self.y, 80, 80)

        #print(f'{int(self.frame_x)}-{self.frame_y}')