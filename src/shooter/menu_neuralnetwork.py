import pyray as pr

from shooter.menu import Menu


class MenuNeuralNetwork(Menu):
    def __init__(self, window_size) -> None:
        super().__init__(window_size)
        self.Title = "Neural Network"
        self.TitleLineWallMargin = 20

    def State(self):
        if pr.is_key_down(pr.KeyboardKey.KEY_ESCAPE):
            return "menu"
        return "neural-network"
