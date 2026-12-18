import pyray as pr

from shooter.menu import Menu


class MenuMain(Menu):
    def __init__(self, window_size: pr.Vector2) -> None:
        super().__init__(window_size)
        self.Options = ["Start", "Settings", "Neural Network", "About", "Quit"]
        self.OptionsTextSize = 40
        self.OptionsTextMargin = 10
        self.OptionsTextColor = pr.WHITE
        self.Title = "AI Battle"
        self.TitleTextSize = 75
        self.TitleMargin = 10

        self.OptionsAreaStarts = self.TitleTextSize - self.TitleMargin * 2
        self.OptionsArea = len(self.Options) * self.OptionsTextSize + len(self.Options) * self.OptionsTextMargin
        self.OptionsAreaStartMargin = (self.WindowSize.y - self.OptionsAreaStarts - self.OptionsArea) / 4

        self.FirstOptionYPosition = (
            self.TitleTextSize
            + self.TitleTextSize
            + self.TitleMargin
            + self.OptionsTextMargin * 0
            + self.OptionsAreaStartMargin
            + self.OptionsTextSize * 0
            + self.OptionsTextSize
        )
        self.AnotherThingi = (self.FirstOptionYPosition - self.OptionsAreaStarts) / 4

    def DrawSelectedUnderline(self):
        text_size = self.GetTextSize(self.Options[self.Select], self.OptionsTextSize)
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

    def Draw(self) -> None:
        super().Draw()
        for i in range(len(self.Options)):
            text_size = self.GetTextSize(self.Options[i], self.OptionsTextSize)
            pr.draw_text(
                self.Options[i],
                int(self.WindowSize.x / 2 - text_size / 2),
                int(self.GetOptionsStarting() + self.OptionsTextSize * i + self.OptionsTextMargin * i),
                self.OptionsTextSize,
                self.OptionsTextColor,
            )
        self.DrawSelectedUnderline()

    def State(self) -> str:
        if pr.is_key_down(pr.KeyboardKey.KEY_ENTER):
            match self.Select:
                case 0:
                    return "player"
                case 1:
                    return "settings"
                case 2:
                    return "neural-network"
                case 3:
                    return "about"
                case 4:
                    return "quit"
                case _:
                    pass
        if pr.is_key_pressed(pr.KeyboardKey.KEY_ESCAPE):
            return "quit"
        return "menu"
