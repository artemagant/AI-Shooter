import pyray as pr


class Menu:
    def __init__(self, window_size) -> None:
        self.WindowSize = window_size
        self.Select = 0
        self.Options = [" "]
        self.OptionsTextSize = 25
        self.OptionsTextMargin = 10
        self.OptionsTextColor = pr.WHITE
        self.Title = "None"
        self.TitleTextSize = 25
        self.TitleMargin = int(self.TitleTextSize / 5)
        self.TitleLineThickness = 3
        self.TitleLineWallMargin = 50

    def Frame(self):
        action = 0
        if pr.is_key_pressed(pr.KeyboardKey.KEY_UP):
            self.Select -= 1
            action = -1
        if pr.is_key_pressed(pr.KeyboardKey.KEY_DOWN):
            self.Select += 1
            action = 1

        if self.Select >= len(self.Options):
            self.Select = 0
        if self.Select < 0:
            self.Select = len(self.Options) - 1

        while self.Options[self.Select] == "":
            self.Select += action

    def GetTextSize(self, text: str, font_size: int) -> int:
        return pr.measure_text(text, font_size) + 10

    def GetOptionsSize(self):
        return (self.OptionsTextSize + self.OptionsTextMargin) * len(self.Options)

    def GetOptionsStarts(self):
        return self.TitleTextSize + self.TitleMargin + self.TitleLineThickness

    def GetOptionsArea(self):
        return self.WindowSize.y - self.GetOptionsStarts()

    def GetOptionsStarting(self):
        return self.GetOptionsArea() / 2 + self.GetOptionsStarts() - self.GetOptionsSize() / 2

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

    def DrawSelectedUnderline(self, text=None):
        if not text:
            text = self.Options[self.Select]
        text_size = self.GetTextSize(text, self.OptionsTextSize)
        pr.draw_line_ex(
            pr.Vector2(
                self.WindowSize.x / 2 - text_size / 2,
                int(
                    self.GetOptionsStarting()
                    + self.OptionsTextSize * self.Select
                    + self.OptionsTextMargin * self.Select
                    + self.OptionsTextSize
                ),
            ),
            pr.Vector2(
                self.WindowSize.x / 2 + text_size / 2 - 10,
                int(
                    self.GetOptionsStarting()
                    + self.OptionsTextSize * self.Select
                    + self.OptionsTextMargin * self.Select
                    + self.OptionsTextSize
                ),
            ),
            2,
            pr.WHITE,
        )

    def Draw(self):
        self.DrawTitle()
        self.DrawTitleLine()
