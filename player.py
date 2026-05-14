# player.py
import arcade
from constants import (
    SCREEN_WIDTH, SCREEN_HEIGHT,
    PLAYER_SPEED, PLAYER_BULLET_SPEED,
    PLAYER_SHOOT_COOLDOWN, PLAYER_LIVES
)
from bullets import Bullet


class Player(arcade.Sprite):

    def __init__(self, bullet_list):
        super().__init__()
        self.texture   = arcade.load_texture("assets/playerShip1_blue.png")
        self.scale     = 0.6
        self.center_x  = SCREEN_WIDTH  // 2
        self.center_y  = 60
        self.lives     = PLAYER_LIVES
        self.score     = 0
        self.bullet_list = bullet_list
        self._shoot_cd = 0.0

    def update(self, delta_time=1/60):
        pass

    def move(self, dx, dy):
        self.center_x = max(20, min(SCREEN_WIDTH  - 20, self.center_x + dx))
        self.center_y = max(20, min(SCREEN_HEIGHT - 20, self.center_y + dy))

    def tick_shoot(self, delta_time, shooting):
        if self._shoot_cd > 0:
            self._shoot_cd -= delta_time
            if self._shoot_cd < 0:
                self._shoot_cd = 0

        if shooting and self._shoot_cd == 0:
            b = Bullet(
                self.center_x,
                self.center_y + 30,
                speed_x=0,
                speed_y=PLAYER_BULLET_SPEED,
                is_enemy=False
            )
            self.bullet_list.append(b)
            self._shoot_cd = PLAYER_SHOOT_COOLDOWN

    def hit(self):
        self.lives -= 1
        return self.lives <= 0