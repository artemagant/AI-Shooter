import pyray as pr

from shooter import player
from shooter.collisions import Collisions

from .map import Map
from .player_like import PlayerLike


class Game:
    def __init__(self, map: Map, walls, player: PlayerLike, enemy: PlayerLike, fps) -> None:
        self.Map = map
        self.Walls = walls
        self.Player = player
        self.Enemy = enemy
        self.FPS = fps
        self.Bullets = []

    def Frame(self, action):
        self.Player.Direction = pr.Vector2(action.DirectionX, action.DirectionY)
        if action.IsShooting:
            shooting_direction = pr.Vector2(action.ShootingDirectionX, action.ShootingDirectionY)
            player.ShootingDirection = shooting_direction
            bullet = self.Player.Shoot(shooting_direction)
            if bullet:
                self.Bullets.append(bullet)
        for bullet in self.Bullets:
            bullet.Frame()
        self.Player.Frame()

        self.Bullets = Collisions.CheckCollisionsOfBulletsWithWallsAndParts(
            self=Collisions(), bullets=self.Bullets, walls=self.Walls, map=self.Map
        )
        self.Player.Update(
            Collisions.CheckCollisionsOfPlayerLikeAndWalls(Collisions(), self.Walls, self.Player, self.FPS)
        )
        self.Player.Update(
            Collisions.CheckCollisionsOfPlayerLikeAndParts(Collisions(), self.Player, self.Map, self.FPS)
        )
        self.Enemy.Update(
            Collisions.CheckCollisionsOfPlayerLikeAndWalls(Collisions(), self.Walls, self.Enemy, self.FPS)
        )
        self.Enemy.Update(Collisions.CheckCollisionsOfPlayerLikeAndParts(Collisions(), self.Enemy, self.Map, self.FPS))

        self.Player.Update(
            Collisions.CheckCollisionsOfPlayerLikeAndBullets(Collisions(), self.Player, self.Bullets, self.FPS)
        )
        self.Enemy.Update(
            Collisions.CheckCollisionsOfPlayerLikeAndBullets(Collisions(), self.Enemy, self.Bullets, self.FPS)
        )

        if self.Enemy.HP <= 0:
            self.Enemy.Dead = True

    def Draw(self):
        if not self.Player.Dead:
            self.Player.Draw()
        if not self.Enemy.Dead:
            self.Enemy.Draw()
        self.Map.Draw()
        for bullet in self.Bullets:
            bullet.Draw()
