import pyray as pr

from shooter.game import Game
from shooter.map import Map
from shooter.menu import Menu
from shooter.player import Player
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

map = Map("./Maps/map.json", window_size, pr.Vector2(25, 25))

player_rect = pr.Rectangle(map.SpawnPoint.x, map.SpawnPoint.y, 25, 25)
player: PlayerLike = PlayerLike(
    rect=pr.Rectangle(player_rect.x, player_rect.y, player_rect.width, player_rect.height),
    speed=5,
    color=pr.WHITE,
    name="Player",
    shooting_cooldown=1,
    max_hp=100,
    damage=10,
    bullet_size=pr.Vector2(7, 7),
    bullet_color=pr.LIGHTGRAY,
    bullet_speed=10,
)

enemy = PlayerLike(rect=pr.Rectangle(100, 100, 10, 10), name="Enemy")

walls = [
    pr.Rectangle(0 - 10, 0 - 10, 10, window_size.y + 20),
    pr.Rectangle(0 - 10, 0 - 10, window_size.x + 20, 10),
    pr.Rectangle(0 - 10, window_size.y, window_size.x + 20, 10),
    pr.Rectangle(window_size.x, 0 - 10, 10, window_size.y + 20),
]
debuging = False

game = Game(map=map, walls=walls, player=player.Copy(), enemy=enemy.Copy())
menu = Menu(window_size)

state = "menu"


def main() -> None:
    pr.init_window(800, 450, "AI Shooter")
    pr.set_target_fps(fps)
    pr.set_exit_key(0)
    global state
    while not pr.window_should_close():
        # Update
        if state == "player":
            direction = Player.GetDirection(Player())
            shooting_direction = Player.GetShootingDirection(Player())
            is_shooting = Player.GetIsShooting(Player(), shooting_direction)
            game.Frame(GameAction(direction, shooting_direction, is_shooting))
        if state == "menu":
            menu.Frame()
        # Draw
        pr.begin_drawing()

        pr.clear_background(pr.BLACK)
        if state in ["player"]:
            game.Draw()
            state = game.State()
        if state == "menu":
            menu.Draw()
            state = menu.State()
            if state == "player":
                game.Update(map, walls, player.Copy(), enemy.Copy())

        if state == "quit":
            pr.end_drawing()
            break

        pr.end_drawing()
    pr.close_window()
