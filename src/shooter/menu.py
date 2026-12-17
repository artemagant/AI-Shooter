import pyray as pr


class Menu:
    def __init__(self) -> None:
        pass

    def Draw(self) -> None:
        pr.draw_line(1, 1, 10, 10, pr.WHITE)

    def State(self) -> str:
        if pr.is_key_down(pr.KeyboardKey.KEY_ENTER):
            return "player"
        return "menu"
