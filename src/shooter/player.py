import pyray as pr

from .bullet import Bullet
from .player_like import PlayerLike


class Player(PlayerLike):
    def UpdateDirection(self):
        direction = pr.Vector2(0, 0)
        if pr.is_key_down(pr.KeyboardKey.KEY_A):
            direction.x -= 1
        if pr.is_key_down(pr.KeyboardKey.KEY_D):
            direction.x += 1
        if pr.is_key_down(pr.KeyboardKey.KEY_W):
            direction.y -= 1
        if pr.is_key_down(pr.KeyboardKey.KEY_S):
            direction.y += 1

        super().UpdateDirection(pr.vector2_normalize(direction))

    def Shoot(self, direction) -> Bullet | None:
        direction = pr.Vector2(0, 0)
        if pr.is_key_down(pr.KeyboardKey.KEY_LEFT):
            direction.x -= 1
        if pr.is_key_down(pr.KeyboardKey.KEY_RIGHT):
            direction.x += 1
        if pr.is_key_down(pr.KeyboardKey.KEY_UP):
            direction.y -= 1
        if pr.is_key_down(pr.KeyboardKey.KEY_DOWN):
            direction.y += 1

        if direction.x != 0 or direction.y != 0:
            return super().Shoot(direction)
        self.Cooldown -= 1 / self.FPS

    def Frame(self) -> None:
        self.UpdateDirection()
        return super().Frame()

    def Draw(self) -> None:
        super().Draw()
        pr.draw_rectangle_lines_ex(self.Rect, 2, pr.GOLD)
