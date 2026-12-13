import json

import pyray as pr


class Map:
    def __init__(self, path: str, window_size) -> None:
        self.Path = path
        self.WindowSize = window_size
        self.Data = self.LoadData()
        self.MapData = self.Data["data"]
        self.MapSize = pr.Vector2(self.Data["size_x"], self.Data["size_y"])
        self.PartSize = self.GetPartSize()
        self.Parts = self.GetParts()

    def LoadData(self):
        data = None
        with open(self.Path, encoding="utf-8") as file:
            data = json.load(file)
        return data

    def GetPartSize(self):
        size = pr.Vector2(0, 0)
        size.x = self.WindowSize.x / self.MapSize.x
        size.y = self.WindowSize.y / self.MapSize.y
        return size

    def GetParts(self):
        parts = []
        for x in range(int(self.MapSize.x)):
            for y in range(int(self.MapSize.y)):
                if self.MapData[y][x] == 1:
                    parts.append(
                        pr.Rectangle(self.PartSize.x * x, self.PartSize.y * y, self.PartSize.x, self.PartSize.y)
                    )
        print(parts[0].height)
        return parts
