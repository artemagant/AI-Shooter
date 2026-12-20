import pyray as pr

from shooter.config import Config
from shooter.entity import Entity


class Bullet(Entity):
    def __init__(self, rect, speed, color, name, direction, damage) -> None:
        super().__init__(rect, speed, color, name)
        self.Direction = direction
        self.Damage = damage

    def Frame(self) -> None:
        self.Direction = pr.vector2_normalize(self.Direction)
        return super().Frame()

    def Draw(self) -> None:
        super().Draw()
        if Config.LoadData(Config())["debugging"]:
            pr.draw_rectangle_lines_ex(self.Rect, 1, pr.PINK)
