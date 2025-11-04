from pico2d import *
from state_machine import StateMachine



class Bird:
    def __init__(self):
        self.x, self.y = 400, 300
        self.image = load_image('bird_animation.png')
        self.frame_x = 0
        self.frame_y = 0


    def update(self):
        self.frame_x = (self.frame_x + 1) % 5
        if self.frame_x == 0:
            self.frame_y = (self.frame_y + 1) % 3

        if self.frame_y == 2 and self.frame_x == 4:
            self.frame_x = 0
            self.frame_y = 0
        #self.state_machine.update()



    def draw(self):
        self.image.clip_composite_draw(self.frame_x * 180, self.frame_y * 170, 180, 170, 0, '', self.x, self.y, 80, 80)