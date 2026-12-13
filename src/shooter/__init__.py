import pyray as pr

from .player import Player

fps = 60

player_rect = pr.Rectangle(10, 10, 25, 25)
player: Player = Player(
    rect=player_rect,
    speed=5,
    color=pr.WHITE,
    shooting_couldown=0.5,
    max_hp=100,
    damage=10,
    bullet_size=pr.Vector2(10, 10),
    bullet_color=pr.WHITE,
    bullet_speed=10,
    fps=fps,
)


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
        pr.end_drawing()
