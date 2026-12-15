import json

import pyray as pr
import pytest

from shooter.map import Map
from shooter.player_like import PlayerLike


@pytest.fixture
def small_map(tmp_path):
    data = {"size_x": 3, "size_y": 3, "data": [[0, 1, 0], [0, 1, 0], [1, 1, 1]]}
    path = tmp_path / "map.json"
    path.write_text(json.dumps(data), ecoding="utf-8")
    return Map(str(path), pr.Vector2(300, 200))


@pytest.fixture
def shooter():
    return PlayerLike(
        rect=pr.Rectangle(0, 0, 25, 25),
        speed=5,
        color=pr.WHITE,
        fps=60,
        shooting_cooldown=0.5,
        max_hp=100,
        damage=10,
        bullet_size=pr.Vector2(10, 10),
        bullet_color=pr.WHITE,
        bullet_speed=10,
    )
