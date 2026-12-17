import pyray as pr

from shooter.game import Game
from shooter.map import Map
from shooter.player_like import PlayerLike


class GameAction:
    def __init__(self, direction, shooting_direction, is_shooting) -> None:
        self.DirectionX = direction.x
        self.DirectionY = direction.y
        self.ShootingDirectionX = shooting_direction.x
        self.ShootingDirectionY = shooting_direction.y
        self.IsShooting = is_shooting


fps = 60
window_size = pr.Vector2(800, 450)

player_rect = pr.Rectangle(100, 100, 25, 25)
player: PlayerLike = PlayerLike(
    rect=player_rect,
    speed=300,
    color=pr.WHITE,
    name="Player",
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

game = Game(
    map=map, walls=walls, player=player, enemy=PlayerLike(rect=pr.Rectangle(100, 100, 10, 10), name="Enemy"), fps=fps
)


def main() -> None:
    pr.init_window(800, 450, "AI Shooter")
    pr.set_target_fps(fps)
    while not pr.window_should_close():
        direction = pr.Vector2(0, 0)
        if pr.is_key_down(pr.KeyboardKey.KEY_A):
            direction.x -= 1
        if pr.is_key_down(pr.KeyboardKey.KEY_D):
            direction.x += 1
        if pr.is_key_down(pr.KeyboardKey.KEY_W):
            direction.y -= 1
        if pr.is_key_down(pr.KeyboardKey.KEY_S):
            direction.y += 1
        shooting_direction = pr.Vector2(0, 0)
        if pr.is_key_down(pr.KeyboardKey.KEY_LEFT):
            shooting_direction.x -= 1
        if pr.is_key_down(pr.KeyboardKey.KEY_RIGHT):
            shooting_direction.x += 1
        if pr.is_key_down(pr.KeyboardKey.KEY_UP):
            shooting_direction.y -= 1
        if pr.is_key_down(pr.KeyboardKey.KEY_DOWN):
            shooting_direction.y += 1
        is_shooting = False
        if shooting_direction.x != 0 or shooting_direction.y != 0:
            is_shooting = True
        if pr.vector2_length(direction) > 1:
            direction = pr.vector2_normalize(direction)
        if pr.vector2_length(shooting_direction) > 0:
            shooting_direction = pr.vector2_normalize(shooting_direction)
        game.Frame(GameAction(direction, shooting_direction, is_shooting))
        pr.begin_drawing()
        pr.clear_background(pr.BLACK)
        game.Draw()
        pr.end_drawing()
