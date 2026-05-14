# waves.py
import arcade
from enemies import spawn_enemy

# Each inner list = one wave.
# Extend this as long as you want.
WAVE_DEFINITIONS = [
    # Wave 1 — pure easy
    ["easy"] * 6,
    # Wave 2 — easy + normal
    ["easy"] * 4 + ["normal"] * 2,
    # Wave 3 — normal heavy
    ["normal"] * 4 + ["mid"] * 2,
    # Wave 4 — mid heavy
    ["mid"] * 4 + ["hard"] * 2,
    # Wave 5 — hard + first extreme
    ["hard"] * 3 + ["extreme"] * 2,
    # Wave 6 — full chaos
    ["mid"] * 2 + ["hard"] * 3 + ["extreme"] * 3,
]


class WaveManager:
    def __init__(self, enemy_list, enemy_bullets_list):
        self.enemy_list         = enemy_list
        self.enemy_bullets_list = enemy_bullets_list
        self.wave_index         = 0
        self.spawn_queue        = []
        self.spawn_timer        = 0.0
        self.spawn_interval     = 0.8   # seconds between each spawn
        self.wave_complete      = False
        self._load_wave(0)

    def _load_wave(self, index):
        if index < len(WAVE_DEFINITIONS):
            self.spawn_queue = list(WAVE_DEFINITIONS[index])
            self.wave_index  = index
            self.wave_complete = False
        else:
            # All waves done — loop from wave 4 (harder mix forever)
            self.spawn_queue = list(WAVE_DEFINITIONS[-1])
            self.wave_index  = len(WAVE_DEFINITIONS) - 1

    @property
    def current_wave_number(self):
        return self.wave_index + 1

    def update(self, delta_time):
        # Spawn enemies from queue
        if self.spawn_queue:
            self.spawn_timer += delta_time
            if self.spawn_timer >= self.spawn_interval:
                self.spawn_timer = 0
                enemy_type = self.spawn_queue.pop(0)
                enemy = spawn_enemy(enemy_type)
                self.enemy_list.append(enemy)
        else:
            # Queue empty — wait for all enemies on screen to die
            if len(self.enemy_list) == 0:
                self._load_wave(self.wave_index + 1)

    def advance_wave(self):
        """Force-skip to next wave (debug/testing)."""
        self._load_wave(self.wave_index + 1)