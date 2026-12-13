import pyray as pr

from .entity import Entity


class Bullet(Entity):
    def __init__(self, rect, speed, color, fps, direction) -> None:
        super().__init__(rect, speed, color, fps)
        self.Direction = direction

    def Frame(self) -> None:
        self.Direction = pr.vector2_normalize(self.Direction)
        return super().Frame()

    def Collided(self, object_id):
        if object_id in range(4):
            return 0
        return super().Collided(object_id)
