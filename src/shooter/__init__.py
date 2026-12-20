import pyray as pr

from shooter.game import Game
from shooter.map import Map
from shooter.menu_about import MenuAbout
from shooter.menu_main import MenuMain
from shooter.menu_neuralnetwork import MenuNeuralNetwork
from shooter.menu_settings import MenuSettings
from shooter.neural_network import Neural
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

player_rect = pr.Rectangle(map.PlayerSpawnPoint.x, map.PlayerSpawnPoint.y, 25, 25)
player: PlayerLike = PlayerLike(
    rect=pr.Rectangle(player_rect.x, player_rect.y, player_rect.width, player_rect.height),
    speed=5,
    color=pr.WHITE,
    name="Player",
    shooting_cooldown=0.2,
    max_hp=100,
    damage=5,
    bullet_size=pr.Vector2(7, 7),
    bullet_color=pr.LIGHTGRAY,
    bullet_speed=10,
)

enemy = PlayerLike(rect=pr.Rectangle(map.EnemySpawnPoint.x, map.EnemySpawnPoint.y, 25, 25), name="Enemy", color=pr.GRAY)

walls = [
    pr.Rectangle(0 - 10, 0 - 10, 10, window_size.y + 20),
    pr.Rectangle(0 - 10, 0 - 10, window_size.x + 20, 10),
    pr.Rectangle(0 - 10, window_size.y, window_size.x + 20, 10),
    pr.Rectangle(window_size.x, 0 - 10, 10, window_size.y + 20),
]
debuging = False

game = Game(window_size, map=map, walls=walls, player=player.Copy(), enemy=enemy.Copy())

menu_main = MenuMain(window_size)
menu_settings = MenuSettings(window_size)
menu_neuralnetwork = MenuNeuralNetwork(window_size)
menu_about = MenuAbout(window_size)

state = "menu"


def main() -> None:
    pr.init_window(800, 450, "AI Shooter")
    pr.set_target_fps(fps)
    pr.set_exit_key(0)
    global state
    while not pr.window_should_close():
        # Update
        match state:
            case "player":
                direction = Player.GetDirection(Player())
                shooting_direction = Player.GetShootingDirection(Player())
                is_shooting = Player.GetIsShooting(Player(), shooting_direction)
                game.Frame(
                    GameAction(direction, shooting_direction, is_shooting),
                    GameAction(
                        pr.vector2_multiply(direction, pr.Vector2(-1, -1)),
                        pr.vector2_multiply(shooting_direction, pr.Vector2(-1, -1)),
                        is_shooting,
                    ),
                )
                if game.Enemy.Dead or game.Player.Dead:
                    game.Update(map, walls, player.Copy(), enemy.Copy())
            case "player_mirror":
                direction = Player.GetDirection(Player())
                shooting_direction = Player.GetShootingDirection(Player())
                is_shooting = Player.GetIsShooting(Player(), shooting_direction)
                game.Frame(
                    GameAction(direction, shooting_direction, is_shooting),
                    GameAction(
                        pr.vector2_multiply(direction, pr.Vector2(-1, -1)),
                        pr.vector2_multiply(shooting_direction, pr.Vector2(-1, -1)),
                        is_shooting,
                    ),
                )
                if game.Enemy.Dead or game.Player.Dead:
                    game.Update(map, walls, player.Copy(), enemy.Copy())

            case "menu":
                menu_main.Frame()
            case "settings":
                menu_settings.Frame()
            case "neural-network":
                menu_neuralnetwork.Frame()
            case "about":
                menu_about.Frame()

        # Draw
        pr.begin_drawing()

        pr.clear_background(pr.BLACK)

        match state:
            case "player":
                game.Draw()
                state = game.State()
            case "player_mirror":
                game.Draw()
                state = game.State()

            case "menu":
                menu_main.Draw()
                state = menu_main.State()
                if state == "player":
                    game.Update(map, walls, player.Copy(), enemy.Copy())
            case "settings":
                menu_settings.Draw()
                state = menu_settings.State()
            case "neural-network":
                menu_neuralnetwork.Draw()
                state = menu_neuralnetwork.State()
            case "about":
                menu_about.Draw()
                state = menu_about.State()
            case "quit":
                pr.end_drawing()
                break
            case _:
                pr.end_drawing()
                break

        pr.end_drawing()
    pr.close_window()


def neural():
    Neural(game)
