import pyray as pr

from .collisions import Collisions
from .game import Game
from .map import Map
from .player import Player

fps = 60
window_size = pr.Vector2(800, 450)

player_rect = pr.Rectangle(100, 100, 25, 25)
player: Player = Player(
    rect=player_rect,
    speed=300,
    color=pr.WHITE,
    fps=fps,
    shooting_cooldown=0.1,
    max_hp=100,
    damage=10,
    bullet_size=pr.Vector2(7, 7),
    bullet_color=pr.LIGHTGRAY,
    bullet_speed=500,
)

walls = [
    pr.Rectangle(0 - 10, 0 - 10, 10, window_size.y + 20),
    pr.Rectangle(0 - 10, 0 - 10, window_size.x + 20, 10),
    pr.Rectangle(0 - 10, window_size.y, window_size.x + 20, 10),
    pr.Rectangle(window_size.x, 0 - 10, 10, window_size.y + 20),
]

map = Map("./Maps/map.json", window_size)

debuging = False

game = Game(player)


def main() -> None:
    pr.init_window(800, 450, "AI Shooter")
    pr.set_target_fps(fps)
    bullets = []
    while not pr.window_should_close():
        __bullet = player.Shoot()
        if __bullet:
            bullets.append(__bullet)
        game.Frame()

        bullets = Collisions.CheckCollisionsOfPartsWithBullets(Collisions(), bullets, walls, map)
        player.Update(Collisions.CheckCollisionsOfPlayerAndWalls(Collisions(), walls, player, fps))
        player.Update(Collisions.CheckCollisionsOfPlayerAndParts(Collisions(), player, map, fps))

        pr.begin_drawing()

        pr.clear_background(pr.BLACK)
        player.Draw()
        map.Draw()

        pr.end_drawing()
