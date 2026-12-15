import pyray as pr

from .map import Map
from .player_like import PlayerLike


class Game:
    def __init__(self, player: PlayerLike) -> None:
        self.Player = player

    def Frame(self):
        self.Player.Frame()
