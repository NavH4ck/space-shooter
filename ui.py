# ui.py
import arcade
from constants import SCREEN_WIDTH, SCREEN_HEIGHT


def draw_hud(score, lives, wave, highscore):

    # Score
    arcade.draw_text(f"Score: {score}", 10, SCREEN_HEIGHT - 28,
                     arcade.color.WHITE, 18, bold=True)

    # High score — top center
    arcade.draw_text(f"Best: {highscore}", SCREEN_WIDTH // 2, SCREEN_HEIGHT - 28,
                     arcade.color.GOLD, 18, bold=True,
                     anchor_x="center")

    # Wave — top right area
    arcade.draw_text(f"Wave: {wave}", SCREEN_WIDTH - 10, SCREEN_HEIGHT - 28,
                     arcade.color.LIGHT_BLUE, 18, bold=True,
                     anchor_x="right")

    # Lives as small cyan squares
    for i in range(lives):
        x = 20 + i * 28
        arcade.draw_rect_filled(
            arcade.XYWH(x, SCREEN_HEIGHT - 50, 18, 18),
            arcade.color.CYAN
        )


def draw_game_over(score, highscore, is_new_record):
    # dark overlay
    arcade.draw_rect_filled(
        arcade.XYWH(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2, 400, 220),
        (0, 0, 0, 200)
    )

    # game over title
    arcade.draw_text("GAME OVER",
                     SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 70,
                     arcade.color.RED, 42, bold=True,
                     anchor_x="center")

    # new record banner
    if is_new_record:
        arcade.draw_text("★ NEW HIGH SCORE! ★",
                         SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 30,
                         arcade.color.GOLD, 22, bold=True,
                         anchor_x="center")

    # score
    arcade.draw_text(f"Score: {score}",
                     SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 10,
                     arcade.color.WHITE, 22,
                     anchor_x="center")

    # high score
    arcade.draw_text(f"Best:  {highscore}",
                     SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 40,
                     arcade.color.GOLD, 22,
                     anchor_x="center")

    # restart prompt
    arcade.draw_text("Press R to restart",
                     SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 80,
                     arcade.color.LIGHT_GRAY, 16,
                     anchor_x="center")