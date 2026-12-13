import pyray as pr

from .map_load import Map
from .player import Player

fps = 60
window_size = pr.Vector2(800, 450)

player_rect = pr.Rectangle(10, 10, 25, 25)
player: Player = Player(
    rect=player_rect,
    speed=5,
    color=pr.WHITE,
    fps=fps,
    shooting_couldown=0.5,
    max_hp=100,
    damage=10,
    bullet_size=pr.Vector2(10, 10),
    bullet_color=pr.WHITE,
    bullet_speed=10,
)

walls = [
    pr.Rectangle(0 - 10, 0 - 10, 10, window_size.y + 20),
    pr.Rectangle(0 - 10, 0 - 10, window_size.x + 20, 10),
    pr.Rectangle(0 - 10, window_size.y, window_size.x + 20, 10),
    pr.Rectangle(window_size.x, 0 - 10, 10, window_size.y + 20),
]

map = Map("./Maps/map.json", window_size)

debuging = False


def main() -> None:
    pr.init_window(800, 450, "AI Shooter")
    pr.set_target_fps(fps)
    bullets = []
    while not pr.window_should_close():
        player.Frame()
        __bullet = player.Shoot()
        if __bullet:
            bullets.append(__bullet)

        pr.begin_drawing()

        pr.clear_background(pr.BLACK)

        player.Draw()

        for _bullet in bullets:
            _bullet.Frame()
            _bullet.Draw()
            for wall in walls:
                if _bullet and pr.check_collision_recs(_bullet.Rect, wall):
                    bullets.remove(_bullet)
                    _bullet = None
            for part in map.Parts:
                if part and _bullet and pr.check_collision_recs(_bullet.Rect, part):
                    bullets.remove(_bullet)
                    _bullet = None
        for wall in walls:
            if pr.check_collision_recs(player.Rect, wall):
                index = walls.index(wall)
                if index == 0:
                    player.Rect.x = wall.x + 13
                if index == 1:
                    player.Rect.y = wall.y + 13
                if index == 2:
                    player.Rect.y = wall.y - 28
                if index == 3:
                    player.Rect.x = wall.x - 28

        for part in map.Parts:
            if not part:
                continue
            pr.draw_rectangle_rec(part, pr.WHITE)
        for i in range(max(len(map.Hitboxes[0]), len(map.Hitboxes[1]), len(map.Hitboxes[2]), len(map.Hitboxes[3]))):
            player_center = player.GetCenter()
            player_radius = player.GetRadius()
            if len(map.Hitboxes[0]) > i and pr.check_collision_circle_rec(
                player_center, player_radius, map.Hitboxes[0][i]
            ):
                player.Rect.x -= player.Speed
            if len(map.Hitboxes[2]) > i and pr.check_collision_circle_rec(
                player_center, player_radius, map.Hitboxes[2][i]
            ):
                player.Rect.x += player.Speed
            if len(map.Hitboxes[1]) > i and pr.check_collision_circle_rec(
                player_center, player_radius, map.Hitboxes[1][i]
            ):
                player.Rect.y -= player.Speed
            if len(map.Hitboxes[3]) > i and pr.check_collision_circle_rec(
                player_center, player_radius, map.Hitboxes[3][i]
            ):
                player.Rect.y += player.Speed

            if not debuging:
                continue
            if len(map.Hitboxes[0]) > i:
                pr.draw_rectangle_rec(map.Hitboxes[0][i], pr.PINK)
            if len(map.Hitboxes[2]) > i:
                pr.draw_rectangle_rec(map.Hitboxes[2][i], pr.PURPLE)
            if len(map.Hitboxes[1]) > i:
                pr.draw_rectangle_rec(map.Hitboxes[1][i], pr.BLUE)
            if len(map.Hitboxes[3]) > i:
                pr.draw_rectangle_rec(map.Hitboxes[3][i], pr.LIME)
        pr.end_drawing()
