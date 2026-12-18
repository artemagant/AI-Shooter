import pyray as pr


class Menu:
    def __init__(self, window_size: pr.Vector2) -> None:
        self.WindowSize = window_size
        self.Select = 0
        self.Options = ["Start", "Settings", "Neural Network", "Quit"]
        self.OptionsTextSize = 50
        self.OptionsTextMargin = 10
        self.OptionsTextColor = pr.WHITE
        self.TitleTextSize = 100

    def Frame(self):
        if pr.is_key_pressed(pr.KeyboardKey.KEY_UP):
            self.Select -= 1
        if pr.is_key_pressed(pr.KeyboardKey.KEY_DOWN):
            self.Select += 1

        if self.Select >= len(self.Options):
            self.Select = 0
        if self.Select < 0:
            self.Select = len(self.Options) - 1

    def Draw(self) -> None:
        pr.draw_text(
            "AI Battle",
            int(self.WindowSize.x / 2 - self.GetTextSize("AI Battle", self.TitleTextSize) / 2),
            int(self.TitleTextSize / 1.5),
            self.TitleTextSize,
            pr.WHITE,
        )
        pr.draw_line_ex(
            pr.Vector2(50, self.TitleTextSize + self.TitleTextSize / 1.5),
            pr.Vector2(self.WindowSize.x - 50, self.TitleTextSize + self.TitleTextSize / 1.5),
            3,
            pr.WHITE,
        )
        for i in range(len(self.Options)):
            text_size = self.GetTextSize(self.Options[i], self.OptionsTextSize)
            pr.draw_text(
                self.Options[i],
                int(self.WindowSize.x / 2 - text_size / 2),
                int(self.WindowSize.y / 2.5 + self.OptionsTextSize * i + self.OptionsTextMargin * i),
                self.OptionsTextSize,
                self.OptionsTextColor,
            )
            if i == self.Select:
                pr.draw_line_ex(
                    pr.Vector2(
                        self.WindowSize.x / 2 - text_size / 2,
                        self.WindowSize.y / 2.5
                        + self.OptionsTextSize * i
                        + self.OptionsTextMargin * i
                        + self.OptionsTextSize,
                    ),
                    pr.Vector2(
                        self.WindowSize.x / 2 + text_size / 2 - 10,
                        self.WindowSize.y / 2.5
                        + self.OptionsTextSize * i
                        + self.OptionsTextMargin * i
                        + self.OptionsTextSize,
                    ),
                    2,
                    pr.WHITE,
                )

    def GetTextSize(self, text: str, font_size: int) -> int:
        return pr.measure_text(text, font_size) + 10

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
                    return "quit"
                case _:
                    pass
        return "menu"
