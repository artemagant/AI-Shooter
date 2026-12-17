import json

import pyray as pr


class Map:
    def __init__(self, path: str, window_size) -> None:
        self.Path = path
        self.Data = self.LoadData()
        self.MapData = self.GetMapData()
        self.MapName = self.GetMapName()
        self.MapSize = self.GetMapSize()
        self.PartSize = self.GetPartSize(window_size)
        self.Parts = self.GetParts()
        self.Hitboxes = self.GetHitboxes()

    def LoadData(self):
        data = None
        with open(self.Path, encoding="utf-8") as file:
            data = json.load(file)
        return data

    def GetMapData(self):
        return self.Data["data"]

    def GetMapName(self):
        return self.Data["name"]

    def GetMapSize(self):
        y = len(self.MapData)
        x = len(self.MapData[0])
        return pr.Vector2(x, y)

    def GetPartSize(self, window_size):
        size = pr.Vector2(0, 0)
        size.x = window_size.x / self.MapSize.x
        size.y = window_size.y / self.MapSize.y
        return size

    def GetParts(self):
        parts = []
        for x in range(int(self.MapSize.x)):
            for y in range(int(self.MapSize.y)):
                if self.MapData[y][x] == 1:
                    parts.append(
                        pr.Rectangle(self.PartSize.x * x, self.PartSize.y * y, self.PartSize.x, self.PartSize.y)
                    )
                else:
                    parts.append(None)
        return parts

    def GetHitboxes(self):
        hitboxes = [[], [], [], []]
        for part in self.Parts:
            if not part:
                continue

            index = self.Parts.index(part)
            x = 0
            y = 0
            while index - self.MapSize.y >= self.MapSize.y:
                index -= self.MapSize.y
                x += 1
            if index >= self.MapSize.y:
                index -= self.MapSize.y
                x += 1
            y = int(index)

            left_wall = pr.Rectangle(part.x, part.y, self.PartSize.x / 10, self.PartSize.y)
            right_wall = pr.Rectangle(
                part.x + self.PartSize.x - self.PartSize.x / 10, part.y, self.PartSize.x / 10, self.PartSize.y
            )
            top_wall = pr.Rectangle(part.x, part.y, self.PartSize.x, self.PartSize.y / 10)
            bottom_wall = pr.Rectangle(
                part.x, part.y + self.PartSize.y - self.PartSize.y / 10, self.PartSize.x, self.PartSize.y / 10
            )

            if x > 0 and self.MapData[y][x - 1] != 1:
                hitboxes[0].append(left_wall)
            if x + 1 < self.MapSize.x and self.MapData[y][x + 1] != 1:
                hitboxes[2].append(right_wall)
            if y > 0 and self.MapData[y - 1][x] != 1:
                hitboxes[1].append(top_wall)
            if y + 1 < self.MapSize.y and self.MapData[y + 1][x] != 1:
                hitboxes[3].append(bottom_wall)

        return hitboxes

    def Draw(self):
        for part in self.Parts:
            if not part:
                continue
            pr.draw_rectangle_rec(part, pr.WHITE)
