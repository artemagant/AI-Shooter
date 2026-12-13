import pyray as pr

from .entity import Entity


class Bullet(Entity):
    def __init__(self, rect, speed, color, direction) -> None:
        super().__init__(rect, speed, color)
        self.Direction = direction

    def Frame(self) -> None:
        self.Direction = pr.vector2_normalize(self.Direction)
        return super().Frame()
