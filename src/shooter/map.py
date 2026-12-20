import json
import math

import pyray as pr

from shooter.config import Config


class Part:
    def __init__(self, rect, color) -> None:
        self.Rect = rect
        self.Color = color


class Map:
    def __init__(self, path: str, window_size=pr.Vector2(0, 0), player_size=pr.Vector2(0, 0)) -> None:
        self.PlayerSpawnPoint = pr.vector2_zero()
        self.EnemySpawnPoint = pr.vector2_zero()
        self.Colors = [None, pr.WHITE, pr.BEIGE, pr.BLUE, pr.PINK]
        self.Path = path
        self.PlayerSize = player_size
        self.Data = self.LoadData()
        self.MapData = self.GetMapData()
        self.MapName = self.GetMapName()
        self.MapSize = self.GetMapSize()
        self.PartSize = self.GetPartSize(window_size)
        self.Parts = self.GetParts()
        self.Hitboxes = self.GetHitboxes()

    def LoadData(self, path=None):
        if not path:
            path = self.Path
        data = None
        with open(path, encoding="utf-8") as file:
            data = json.load(file)
        return data

    def GetName(self, path):
        return self.LoadData(path)["name"]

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
                if not self.MapData[y][x] in (0, 8, 9):
                    parts.append(
                        Part(
                            pr.Rectangle(self.PartSize.x * x, self.PartSize.y * y, self.PartSize.x, self.PartSize.y),
                            self.Colors[self.MapData[y][x]],
                        )
                    )
                elif self.MapData[y][x] == 9:
                    self.PlayerSpawnPoint = pr.Vector2(
                        self.PartSize.x * x + self.PartSize.x / 2 - self.PlayerSize.x / 2,
                        self.PartSize.y * y + self.PartSize.y / 2 - self.PlayerSize.y / 2,
                    )
                    parts.append(None)
                elif self.MapData[y][x] == 8:
                    self.EnemySpawnPoint = pr.Vector2(
                        self.PartSize.x * x + self.PartSize.x / 2 - self.PlayerSize.x / 2,
                        self.PartSize.y * y + self.PartSize.y / 2 - self.PlayerSize.y / 2,
                    )
                    parts.append(None)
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

            left_wall = pr.Rectangle(part.Rect.x, part.Rect.y, self.PartSize.x / 10, self.PartSize.y)
            right_wall = pr.Rectangle(
                part.Rect.x + self.PartSize.x - self.PartSize.x / 10, part.Rect.y, self.PartSize.x / 10, self.PartSize.y
            )
            top_wall = pr.Rectangle(part.Rect.x, part.Rect.y, self.PartSize.x, self.PartSize.y / 10)
            bottom_wall = pr.Rectangle(
                part.Rect.x, part.Rect.y + self.PartSize.y - self.PartSize.y / 10, self.PartSize.x, self.PartSize.y / 10
            )

            if x > 0 and self.MapData[y][x - 1] in (0, 8, 9):
                hitboxes[0].append(left_wall)
            if x + 1 < self.MapSize.x and self.MapData[y][x + 1] in (0, 8, 9):
                hitboxes[2].append(right_wall)
            if y > 0 and self.MapData[y - 1][x] in (0, 9):
                hitboxes[1].append(top_wall)
            if y + 1 < self.MapSize.y and self.MapData[y + 1][x] in (0, 8, 9):
                hitboxes[3].append(bottom_wall)

        return hitboxes

    def Draw(self):
        for part in self.Parts:
            if not part:
                continue
            pr.draw_rectangle_rec(part.Rect, part.Color)

        if Config.LoadData(Config())["debugging"]:
            for hitboxes in self.Hitboxes:
                for hitbox in hitboxes:
                    pr.draw_rectangle_lines_ex(hitbox, 1, pr.PINK)

    def GetMapAround(self, position: pr.Vector2):
        parts = []
        for x in range(int(self.MapSize.x)):
            for y in range(int(self.MapSize.y)):
                part = [pr.Vector2(self.PartSize.x * x, self.PartSize.y * y), self.MapData[y][x]]
                if pr.vector2_distance(position, part[0]) < 2 * math.sqrt((self.PartSize.x**2 + self.PartSize.y**2)):
                    parts.append(part)
        ret = []
        for i in range(16):
            if i < len(parts):
                ret.append(parts[i][1])
            else:
                ret.append(0)

        return ret
