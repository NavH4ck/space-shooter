# main.py

import arcade
import traceback

from constants   import SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE, PLAYER_SPEED
from player      import Player
from waves       import WaveManager
from ui          import draw_hud, draw_game_over
from highscore   import load_highscore, save_highscore


class GameWindow(arcade.Window):

    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
        arcade.set_background_color(arcade.color.BLACK)

        # scrolling background
        self.bg_texture   = arcade.load_texture("assets/black.png")
        self.bg_y         = 0.0

        # load high score once at startup
        self.highscore    = load_highscore()
        self.is_new_record = False

        self.game_over    = False
        self._setup()

    def _setup(self):
        self.player_bullets = arcade.SpriteList()
        self.enemy_bullets  = arcade.SpriteList()
        self.enemy_list     = arcade.SpriteList()
        self.player_list    = arcade.SpriteList()

        self.player = Player(self.player_bullets)
        self.player_list.append(self.player)

        self.wave_manager  = WaveManager(self.enemy_list, self.enemy_bullets)
        self.game_over     = False
        self.is_new_record = False
        self.keys_held     = set()

    def on_key_press(self, key, modifiers):
        self.keys_held.add(key)
        if key == arcade.key.R and self.game_over:
            self._setup()
        if key == arcade.key.N:
            self.wave_manager.advance_wave()

    def on_key_release(self, key, modifiers):
        self.keys_held.discard(key)

    def _trigger_game_over(self):
        self.game_over = True
        # save score and check if it's a new record
        self.is_new_record = save_highscore(self.player.score)
        self.highscore     = load_highscore()

    def on_update(self, delta_time):
        if self.game_over:
            return

        # scroll background
        self.bg_y -= 1.5
        if self.bg_y < -SCREEN_HEIGHT:
            self.bg_y = 0

        # movement
        dx = 0
        dy = 0
        if arcade.key.LEFT  in self.keys_held or arcade.key.A in self.keys_held:
            dx = -PLAYER_SPEED
        if arcade.key.RIGHT in self.keys_held or arcade.key.D in self.keys_held:
            dx =  PLAYER_SPEED
        if arcade.key.UP    in self.keys_held or arcade.key.W in self.keys_held:
            dy =  PLAYER_SPEED
        if arcade.key.DOWN  in self.keys_held or arcade.key.S in self.keys_held:
            dy = -PLAYER_SPEED
        self.player.move(dx, dy)

        # shooting
        self.player.tick_shoot(delta_time, arcade.key.SPACE in self.keys_held)

        # update sprites
        self.player_bullets.update()
        self.enemy_bullets.update()
        self.enemy_list.update(delta_time)
        self.wave_manager.update(delta_time)

        # extreme enemies shoot back
        for enemy in self.enemy_list:
            if enemy.can_shoot:
                enemy.try_shoot(delta_time, self.enemy_bullets)

        # player bullets hit enemies
        for bullet in list(self.player_bullets):
            hit_list = arcade.check_for_collision_with_list(
                bullet, self.enemy_list
            )
            for enemy in hit_list:
                bullet.remove_from_sprite_lists()
                if enemy.take_hit():
                    self.player.score += enemy.score_val
                    enemy.remove_from_sprite_lists()
                break

        # enemy bullets hit player
        hit = arcade.check_for_collision_with_list(
            self.player, self.enemy_bullets
        )
        if hit:
            for b in hit:
                b.remove_from_sprite_lists()
            if self.player.hit():
                self._trigger_game_over()

        # enemies ram player
        rammed = arcade.check_for_collision_with_list(
            self.player, self.enemy_list
        )
        if rammed:
            for e in rammed:
                e.remove_from_sprite_lists()
            if self.player.hit():
                self._trigger_game_over()

    def on_draw(self):
        self.clear()

        # scrolling background
        arcade.draw_texture_rect(
            self.bg_texture,
            arcade.XYWH(SCREEN_WIDTH // 2,
                        SCREEN_HEIGHT // 2 + self.bg_y,
                        SCREEN_WIDTH, SCREEN_HEIGHT)
        )
        arcade.draw_texture_rect(
            self.bg_texture,
            arcade.XYWH(SCREEN_WIDTH // 2,
                        SCREEN_HEIGHT // 2 + self.bg_y + SCREEN_HEIGHT,
                        SCREEN_WIDTH, SCREEN_HEIGHT)
        )

        self.enemy_list.draw()
        self.player_bullets.draw()
        self.enemy_bullets.draw()
        self.player_list.draw()

        for enemy in self.enemy_list:
            enemy.draw_health_bar()

        draw_hud(
            score=self.player.score,
            lives=self.player.lives,
            wave=self.wave_manager.current_wave_number,
            highscore=self.highscore,
        )

        if self.game_over:
            draw_game_over(
                score=self.player.score,
                highscore=self.highscore,
                is_new_record=self.is_new_record,
            )


def main():
    window = GameWindow()
    arcade.run()


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("\n--- GAME CRASHED ---")
        print("Error:", e)
        traceback.print_exc()
        input("\nPress Enter to close...")