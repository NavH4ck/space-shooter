# enemies.py
import arcade
import random
from constants import (
    SCREEN_WIDTH, ENEMY_HP, ENEMY_SPEED,
    ENEMY_SCALE, ENEMY_IMAGE, ENEMY_COLOR, ENEMY_SCORE
)
from bullets import Bullet


class BaseEnemy(arcade.Sprite):

    enemy_type = "base"

    def __init__(self):
        super().__init__()

        self.hp        = ENEMY_HP[self.enemy_type]
        self.max_hp    = self.hp
        self.speed     = ENEMY_SPEED[self.enemy_type]
        self.score_val = ENEMY_SCORE[self.enemy_type]
        self.can_shoot = False

        # load real PNG
        self.texture   = arcade.load_texture(ENEMY_IMAGE[self.enemy_type])
        self.scale     = ENEMY_SCALE[self.enemy_type]

        self.center_x  = random.randint(40, SCREEN_WIDTH - 40)
        self.center_y  = 650

        self.shoot_timer = random.uniform(1.5, 3.0)

    def take_hit(self):
        self.hp -= 1
        return self.hp <= 0

    def update(self, delta_time=1/60):
        self.center_y -= self.speed
        if self.center_y < -60:
            self.remove_from_sprite_lists()

    def draw_health_bar(self):
        bar_w = 40
        bar_h = 5
        x     = self.center_x
        y     = self.center_y + self.height / 2 + 8
        ratio = self.hp / self.max_hp

        arcade.draw_rect_filled(
            arcade.XYWH(x, y, bar_w, bar_h),
            arcade.color.DARK_RED
        )
        arcade.draw_rect_filled(
            arcade.XYWH(x - bar_w / 2 + (bar_w * ratio) / 2, y, bar_w * ratio, bar_h),
            arcade.color.GREEN
        )


class EasyEnemy(BaseEnemy):
    enemy_type = "easy"


class NormalEnemy(BaseEnemy):
    enemy_type = "normal"

    def __init__(self):
        super().__init__()
        self._drift = random.choice([-1, 1]) * 0.8

    def update(self, delta_time=1/60):
        self.center_x += self._drift
        if self.center_x < 20 or self.center_x > SCREEN_WIDTH - 20:
            self._drift *= -1
        super().update(delta_time)


class MidEnemy(BaseEnemy):
    enemy_type = "mid"

    def __init__(self):
        super().__init__()
        self._drift = random.choice([-1, 1]) * 1.4

    def update(self, delta_time=1/60):
        self.center_x += self._drift
        if self.center_x < 20 or self.center_x > SCREEN_WIDTH - 20:
            self._drift *= -1
        super().update(delta_time)


class HardEnemy(BaseEnemy):
    enemy_type = "hard"

    def __init__(self):
        super().__init__()
        self._drift = random.choice([-1, 1]) * 2.0

    def update(self, delta_time=1/60):
        self.center_x += self._drift
        if self.center_x < 20 or self.center_x > SCREEN_WIDTH - 20:
            self._drift *= -1
        super().update(delta_time)


class ExtremeEnemy(BaseEnemy):
    enemy_type = "extreme"

    def __init__(self):
        super().__init__()
        self.can_shoot   = True
        self.shoot_timer = random.uniform(1.0, 2.5)
        self._drift      = random.choice([-1, 1]) * 2.5

    def update(self, delta_time=1/60):
        self.center_x += self._drift
        if self.center_x < 20 or self.center_x > SCREEN_WIDTH - 20:
            self._drift *= -1
        super().update(delta_time)

    def try_shoot(self, delta_time, enemy_bullets_list):
        self.shoot_timer -= delta_time
        if self.shoot_timer <= 0:
            b = Bullet(self.center_x, self.center_y - 20,
                       speed_x=0, speed_y=-5, is_enemy=True)
            enemy_bullets_list.append(b)
            self.shoot_timer = random.uniform(1.0, 2.5)


ENEMY_CLASSES = {
    "easy":    EasyEnemy,
    "normal":  NormalEnemy,
    "mid":     MidEnemy,
    "hard":    HardEnemy,
    "extreme": ExtremeEnemy,
}

def spawn_enemy(enemy_type):
    return ENEMY_CLASSES[enemy_type]()