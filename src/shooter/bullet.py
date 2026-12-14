import pyray as pr

from .entity import Entity


class Bullet(Entity):
    def __init__(self, rect, speed, color, fps, direction) -> None:
        super().__init__(rect, speed, color, fps)
        self.Direction = direction

    def Frame(self) -> None:
        self.Direction = pr.vector2_normalize(self.Direction)
        return super().Frame()
