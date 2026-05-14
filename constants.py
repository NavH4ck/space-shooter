# constants.py

SCREEN_WIDTH  = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE  = "Space Shooter"

# Player
PLAYER_SPEED         = 5
PLAYER_BULLET_SPEED  = 10
PLAYER_SHOOT_COOLDOWN = 0.25
PLAYER_LIVES         = 3

# Bullet
BULLET_RADIUS = 5

# Enemy HP
ENEMY_HP = {
    "easy":    3,
    "normal":  5,
    "mid":     9,
    "hard":    12,
    "extreme": 20,
}

# Enemy speed
ENEMY_SPEED = {
    "easy":    1.5,
    "normal":  2.2,
    "mid":     2.8,
    "hard":    3.8,
    "extreme": 5.0,
}

# Enemy sizes (scale down the PNG)
ENEMY_SCALE = {
    "easy":    0.6,
    "normal":  0.7,
    "mid":     0.8,
    "hard":    0.9,
    "extreme": 1.0,
}

# Enemy asset filenames
ENEMY_IMAGE = {
    "easy":    "assets/enemyBlack1.png",
    "normal":  "assets/enemyBlue1.png",
    "mid":     "assets/enemyGreen1.png",
    "hard":    "assets/enemyRed1.png",
    "extreme": "assets/enemyRed2.png",
}

# Score per kill
ENEMY_SCORE = {
    "easy":    10,
    "normal":  25,
    "mid":     50,
    "hard":    100,
    "extreme": 250,
}

import arcade
ENEMY_COLOR = {
    "easy":    arcade.color.LIGHT_GRAY,
    "normal":  arcade.color.LIGHT_BLUE,
    "mid":     arcade.color.GREEN,
    "hard":    arcade.color.ORANGE,
    "extreme": arcade.color.RED,
}