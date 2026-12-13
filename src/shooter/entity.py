import pyray as pr


class Entity:
    def __init__(self, rect, speed, color, fps) -> None:
        self.Rect = rect
        self.Speed = speed
        self.Color = color
        self.FPS = fps
        self.Direction = pr.vector2_zero()

    def UpdateDirection(self, direction):
        self.Direction = direction

    def Draw(self) -> None:
        pr.draw_rectangle_rec(self.Rect, self.Color)

    def Frame(self) -> None:
        self.Rect.x += self.Speed * self.Direction.x
        self.Rect.y += self.Speed * self.Direction.y

    def Collided(self, object_id):
        pass
