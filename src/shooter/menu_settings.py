import pyray as pr

from shooter.config import Config
from shooter.map import Map
from shooter.menu import Menu


class MenuSettings(Menu):
    def __init__(self, window_size) -> None:
        super().__init__(window_size)
        self.Title = "Settings"
        self.TitleLineWallMargin = 20

        self.OptionsTextSize = 40
        self.OptionsTextMargin = 20

        self.ConfigList = list(Config().LoadData().items())
        self.Values = []
        for config in self.ConfigList:
            self.Options.append(config[0])
            self.Values.append(config[1])

        print(self.GetOptionsSize())

    def UpdateValues(self):
        self.ConfigList = list(Config().LoadData().items())
        self.Values = []
        for config in self.ConfigList:
            self.Values.append(config[1])

    def Frame(self):
        super().Frame()
        if pr.is_key_pressed(pr.KeyboardKey.KEY_ENTER):
            match self.Select:
                case 0:
                    Config.SaveData(Config(), debugging=not self.Values[0], map_path=self.Values[1])
                    self.UpdateValues()

    def State(self):
        if pr.is_key_down(pr.KeyboardKey.KEY_ESCAPE):
            return "menu"
        return "settings"

    def Draw(self):
        super().Draw()
        for i in range(len(self.Options)):
            text = f"{self.Options[i]}: {self.Values[i]}"
            if i == 1:
                text = f"{self.Options[i]}: {Map.GetMapName(Map(self.Values[1]))}"
            pr.draw_text(
                text,
                int(self.WindowSize.x / 2 - self.GetTextSize(text, self.OptionsTextSize) / 2),
                int(self.GetOptionsStarting() + self.OptionsTextSize * i + self.OptionsTextMargin * i),
                self.OptionsTextSize,
                pr.WHITE,
            )
        text = f"{self.Options[self.Select]}: {self.Values[self.Select]}"
        if self.Select == 1:
            text = f"{self.Options[i]}: {Map.GetMapName(Map(self.Values[1]))}"
        pr.draw_line(
            int(self.WindowSize.x / 2 - self.GetTextSize(text, self.OptionsTextSize) / 2),
            int(
                self.GetOptionsStarting()
                + self.OptionsTextSize * self.Select
                + self.OptionsTextMargin * self.Select
                + self.OptionsTextSize
            ),
            int(self.WindowSize.x / 2 - self.GetTextSize(text, self.OptionsTextSize) / 2)
            + self.GetTextSize(text, self.OptionsTextSize)
            - 10,
            int(
                self.GetOptionsStarting()
                + self.OptionsTextSize * self.Select
                + self.OptionsTextMargin * self.Select
                + self.OptionsTextSize
            ),
            pr.WHITE,
        )
