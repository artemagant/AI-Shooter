import pyray as pr

from shooter.menu import Menu


class MenuNeuralNetwork(Menu):
    def __init__(self, window_size) -> None:
        super().__init__(window_size)
        self.Title = "Neural Network"
        self.TitleLineWallMargin = 20

        self.Options = ["Model Path", "", "TRAIN"]

        self.LogsMargin = 20
        self.LogsTextSize = 15
        self.LogsTextColor = pr.GRAY

    def State(self):
        if pr.is_key_down(pr.KeyboardKey.KEY_ESCAPE):
            return "menu"
        return "neural-network"

    def DrawLogs(self):
        pr.draw_text(
            "found new weights with score of 100. Saving",
            485,
            self.TitleTextSize + self.TitleLineThickness + self.LogsMargin,
            self.LogsTextSize,
            self.LogsTextColor,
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
        self.DrawLogs()
