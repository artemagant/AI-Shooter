import pyray as pr


class Entity:
    def __init__(self, rect=None, speed=10.0, color=pr.WHITE, name="None", fps=60.0) -> None:
        if not rect:
            self.Rect = pr.Rectangle(0, 0, 10, 10)
        else:
            self.Rect = rect
        self.Speed = speed
        self.Color = color
        self.Name = name
        self.FPS = fps
        self.Direction = pr.vector2_zero()

    def UpdateDirection(self, direction):
        self.Direction = direction

    def Draw(self) -> None:
        pr.draw_rectangle_rec(self.Rect, self.Color)

    def Frame(self) -> None:
        self.Rect.x += self.Speed * self.Direction.x * 1 / self.FPS
        self.Rect.y += self.Speed * self.Direction.y * 1 / self.FPS

    def Update(self, new: Entity):
        self.Rect = pr.Rectangle(new.Rect.x, new.Rect.y, new.Rect.width, new.Rect.height)
        self.Speed = new.Speed
        self.Color = new.Color
        self.FPS = new.FPS
        self.Direction = new.Direction
