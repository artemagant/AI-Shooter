import pyray as pr

from shooter.menu import Menu


class MenuMain(Menu):
    def __init__(self, window_size: pr.Vector2) -> None:
        super().__init__(window_size)
        self.Options = ["Start", "Settings", "Neural Network", "Quit"]
        self.OptionsTextSize = 50
        self.OptionsTextMargin = 10
        self.OptionsTextColor = pr.WHITE
        self.Title = "AI Battle"
        self.TitleTextSize = 50

    def Draw(self) -> None:
        super().Draw()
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
        if pr.is_key_pressed(pr.KeyboardKey.KEY_ESCAPE):
            return "quit"
        return "menu"
