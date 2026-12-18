import pyray as pr

from shooter.menu import Menu


class MenuSettings(Menu):
    def __init__(self, window_size) -> None:
        super().__init__(window_size)
        self.Title = "Settings"
        self.TitleLineWallMargin = 20

    def Frame(self):
        pass

    def State(self):
        if pr.is_key_down(pr.KeyboardKey.KEY_ESCAPE):
            return "menu"
        return "settings"

    def GetTextSize(self, text: str, font_size: int) -> int:
        return pr.measure_text(text, font_size) + 10

    def Draw(self):
        super().Draw()
