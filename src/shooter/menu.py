import pyray as pr


class Menu:
    def __init__(self, window_size) -> None:
        self.WindowSize = window_size
        self.Select = 0
        self.Options = []
        self.Title = "None"
        self.TitleTextSize = 30
        self.TitleMargin = int(self.TitleTextSize / 5)
        self.TitleLineThickness = 3
        self.TitleLineWallMargin = 50

    def Frame(self):
        if pr.is_key_pressed(pr.KeyboardKey.KEY_UP):
            self.Select -= 1
        if pr.is_key_pressed(pr.KeyboardKey.KEY_DOWN):
            self.Select += 1

        if self.Select >= len(self.Options):
            self.Select = 0
        if self.Select < 0:
            self.Select = len(self.Options) - 1

    def GetTextSize(self, text: str, font_size: int) -> int:
        return pr.measure_text(text, font_size) + 10

    def DrawTitle(self):
        pr.draw_text(
            self.Title,
            int(self.WindowSize.x / 2 - self.GetTextSize(self.Title, self.TitleTextSize) / 2),
            self.TitleMargin,
            self.TitleTextSize,
            pr.WHITE,
        )

    def DrawTitleLine(self):
        pr.draw_line_ex(
            pr.Vector2(self.TitleLineWallMargin, self.TitleTextSize + self.TitleMargin * 2),
            pr.Vector2(self.WindowSize.x - self.TitleLineWallMargin, self.TitleTextSize + self.TitleMargin * 2),
            self.TitleLineThickness,
            pr.WHITE,
        )

    def Draw(self):
        self.DrawTitle()
        self.DrawTitleLine()
