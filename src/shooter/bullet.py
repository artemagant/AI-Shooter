import pyray as pr

from .entity import Entity


class Bullet(Entity):
    def __init__(self, rect, speed, color, name, direction, damage) -> None:
        super().__init__(rect, speed, color, name)
        self.Direction = direction
        self.Damage = damage

    def Frame(self) -> None:
        self.Direction = pr.vector2_normalize(self.Direction)
        return super().Frame()
