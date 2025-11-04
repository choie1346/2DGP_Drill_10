from pico2d import *
from state_machine import StateMachine
import game_framework

# bird speed


# bird action speed
TIME_PER_ACTION = 0.3
ACTION_PER_TIME = 1.0 / TIME_PER_ACTION
FRAMES_PER_ACTION_X = 5


class Bird:
    def __init__(self):
        self.x, self.y = 400, 300
        self.image = load_image('bird_animation.png')
        self.frame_x = 0
        self.frame_y = 2
        self.prev_frame = 0


    def update(self):
        self.frame_x = (self.frame_x + FRAMES_PER_ACTION_X * ACTION_PER_TIME * game_framework.frame_time) % 5

        if self.frame_x < self.prev_frame:
            self.frame_y = (self.frame_y - 1) % 3

        if int(self.frame_x) == 4 and self.frame_y == 0:
            self.frame_x, self.frame_y = 0, 2

        self.prev_frame = self.frame_x
        #self.state_machine.update()



    def draw(self):
        self.image.clip_composite_draw(int(self.frame_x) * 180, self.frame_y * 170, 180, 170, 0, '', self.x, self.y, 80, 80)
        print(f'{int(self.frame_x)}-{self.frame_y}')