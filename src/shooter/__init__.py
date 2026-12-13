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
                if _bullet and pr.check_collision_recs(_bullet.Rect, part):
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
            pr.draw_rectangle_rec(part, pr.WHITE)
        for part in map.Parts:
            left_wall = pr.Rectangle(part.x, part.y, map.PartSize.x / 10, map.PartSize.y)
            right_wall = pr.Rectangle(
                part.x + map.PartSize.x - map.PartSize.x / 10, part.y, map.PartSize.x / 10, map.PartSize.y
            )
            top_wall = pr.Rectangle(part.x, part.y, map.PartSize.x, map.PartSize.y / 10)
            bottom_wall = pr.Rectangle(
                part.x, part.y + map.PartSize.y - map.PartSize.y / 10, map.PartSize.x, map.PartSize.y / 10
            )

            if pr.check_collision_recs(player.Rect, left_wall):
                player.Rect.x -= player.Speed
            if pr.check_collision_recs(player.Rect, right_wall):
                player.Rect.x += player.Speed
            if pr.check_collision_recs(player.Rect, top_wall):
                player.Rect.y -= player.Speed
            if pr.check_collision_recs(player.Rect, bottom_wall):
                player.Rect.y += player.Speed

            # pr.draw_rectangle_rec(left_wall, pr.PINK)
            # pr.draw_rectangle_rec(right_wall, pr.PURPLE)
            # pr.draw_rectangle_rec(top_wall, pr.BLUE)
            # pr.draw_rectangle_rec(bottom_wall, pr.LIME)
        pr.end_drawing()
