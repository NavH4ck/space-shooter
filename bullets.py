# bullets.py
import arcade
from constants import BULLET_RADIUS


class Bullet(arcade.Sprite):

    def __init__(self, x, y, speed_x=0, speed_y=10, is_enemy=False):
        super().__init__()

        # use real laser images
        if is_enemy:
            self.texture = arcade.load_texture("assets/laserRed01.png")
        else:
            self.texture = arcade.load_texture("assets/laserBlue01.png")

        self.scale     = 0.6
        self.center_x  = x
        self.center_y  = y
        self.change_x  = speed_x
        self.change_y  = speed_y

    def update(self, delta_time=1/60):
        self.center_x += self.change_x
        self.center_y += self.change_y

        if (self.center_y > 700 or self.center_y < -20 or
                self.center_x < -20 or self.center_x > 900):
            self.remove_from_sprite_lists()