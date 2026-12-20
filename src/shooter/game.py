import numpy as np
import pyray as pr

from shooter.collisions import Collisions
from shooter.config import Config
from shooter.map import Map
from shooter.player_like import PlayerLike


class Game:
    def __init__(self, window_size: pr.Vector2, map: Map, walls, player: PlayerLike, enemy: PlayerLike) -> None:
        self.WindowSize = window_size
        self.Map = map
        self.Walls = walls
        self.Player = player
        self.Enemy = enemy
        self.Bullets = []
        self.Score = 0

    def Frame(self, player_action, enemy_action):

        player_last = self.Player.Copy()
        enemy_last = self.Enemy.Copy()

        self.Player.Direction = pr.Vector2(player_action.DirectionX, player_action.DirectionY)
        if player_action.IsShooting:
            shooting_direction = pr.Vector2(player_action.ShootingDirectionX, player_action.ShootingDirectionY)
            self.Player.ShootingDirection = shooting_direction
            bullet = self.Player.Shoot(shooting_direction)
            if bullet:
                self.Bullets.append(bullet)
        self.Enemy.Direction = pr.Vector2(enemy_action.DirectionX, enemy_action.DirectionY)
        if enemy_action.IsShooting:
            shooting_direction = pr.Vector2(enemy_action.ShootingDirectionX, enemy_action.ShootingDirectionY)
            self.Enemy.ShootingDirection = shooting_direction
            bullet = self.Enemy.Shoot(shooting_direction)
            if bullet:
                self.Bullets.append(bullet)
        for bullet in self.Bullets:
            bullet.Frame()
        self.Player.Frame()
        self.Enemy.Frame()

        self.Bullets = Collisions.CheckCollisionsOfBulletsWithWallsAndParts(
            self=Collisions(), bullets=self.Bullets, walls=self.Walls, map=self.Map
        )
        self.Player.Update(Collisions.CheckCollisionsOfPlayerLikeAndWalls(Collisions(), self.Walls, self.Player))
        self.Player.Update(Collisions.CheckCollisionsOfPlayerLikeAndParts(Collisions(), self.Player, self.Map))
        self.Enemy.Update(Collisions.CheckCollisionsOfPlayerLikeAndWalls(Collisions(), self.Walls, self.Enemy))
        self.Enemy.Update(Collisions.CheckCollisionsOfPlayerLikeAndParts(Collisions(), self.Enemy, self.Map))

        self.Player.Update(Collisions.CheckCollisionsOfPlayerLikeAndBullets(Collisions(), self.Player, self.Bullets)[0])
        self.Enemy.Update(Collisions.CheckCollisionsOfPlayerLikeAndBullets(Collisions(), self.Enemy, self.Bullets)[0])

        self.Bullets = Collisions.CheckCollisionsOfPlayerLikeAndBullets(Collisions(), self.Player, self.Bullets)[1]
        self.Bullets = Collisions.CheckCollisionsOfPlayerLikeAndBullets(Collisions(), self.Enemy, self.Bullets)[1]

        if player_last.HP > self.Player.HP:
            self.Score -= 1
        elif player_last.HP == self.Player.HP:
            self.Score -= 0.0001

        if enemy_last.HP > self.Enemy.HP:
            self.Score += 10

        self.Score -= 0.0001 * pr.vector2_distance(
            pr.Vector2(self.Player.Rect.x, self.Player.Rect.y), pr.Vector2(self.Enemy.Rect.x, self.Enemy.Rect.y)
        )

        if (
            self.Player.GetPosition().x - self.Enemy.GetPosition().x > 0
            and self.Player.ShootingDirection.x in (0, -1)
            or self.Player.GetPosition().x - self.Enemy.GetPosition().x < 0
            and self.Player.ShootingDirection.x in (0, 1)
        ):
            self.Score += 1
        else:
            self.Score -= 0.1

        if (
            self.Player.GetPosition().y - self.Enemy.GetPosition().y > 0
            and self.Player.ShootingDirection.y in (0, -1)
            or self.Player.GetPosition().y - self.Enemy.GetPosition().y < 0
            and self.Player.ShootingDirection.y in (0, 1)
        ):
            self.Score += 1
        else:
            self.Score -= 0.1

    def DrawStats(self):
        pr.draw_text(f"{int(self.Player.HP)}/{int(self.Player.MaxHP)}", 100, 12, 25, pr.RED)
        text = f"{int(self.Enemy.HP)}/{int(self.Enemy.MaxHP)}"
        pr.draw_text(
            text,
            int(self.WindowSize.x - 100 - pr.measure_text(text, 25)),
            int(self.WindowSize.y - 12 - 25),
            25,
            pr.RED,
        )

    def Draw(self):
        for bullet in self.Bullets:
            bullet.Draw()
        if not self.Player.Dead:
            self.Player.Draw()
        if not self.Enemy.Dead:
            self.Enemy.Draw()
        self.Map.Draw()
        self.DrawStats()
        if Config.LoadData(Config())["debugging"]:
            pr.draw_text(f"{round(1 / pr.get_frame_time(), 5)}", 10, 10, 10, pr.PINK)

    def Update(self, map: Map, walls, player: PlayerLike, enemy: PlayerLike):
        self.Map = map
        self.Walls = walls
        self.Player = player
        self.Enemy = enemy
        self.Bullets = []
        self.Score = 0

    def State(self) -> str:
        if pr.is_key_down(pr.KeyboardKey.KEY_ESCAPE):
            return "menu"
        return "player_neural"

    def Describe(self, player_like: PlayerLike):
        around = self.Map.GetMapAround(pr.Vector2(player_like.Rect.x, player_like.Rect.y))
        return np.array(
            [
                self.WindowSize.x,
                self.WindowSize.y,
                self.Player.Rect.x,
                self.Player.Rect.y,
                self.Player.Rect.width,
                self.Player.Rect.height,
                self.Player.BulletSize.x,
                self.Player.BulletSize.y,
                self.Player.BulletSpeed,
                self.Player.Damage,
                self.Player.Speed,
                self.Player.MaxHP,
                self.Player.HP,
                self.Player.ShootingCooldown,
                self.Player.Cooldown,
                self.Enemy.Rect.x,
                self.Enemy.Rect.y,
                self.Enemy.Rect.width,
                self.Enemy.Rect.height,
                self.Enemy.BulletSize.x,
                self.Enemy.BulletSize.y,
                self.Enemy.BulletSpeed,
                self.Enemy.Damage,
                self.Enemy.Speed,
                self.Enemy.MaxHP,
                self.Enemy.HP,
                self.Enemy.ShootingCooldown,
                self.Enemy.Cooldown,
                len(self.Bullets),
                self.Map.MapSize.x,
                self.Map.MapSize.y,
                around[0],
                around[1],
                around[2],
                around[3],
                around[4],
                around[5],
                around[6],
                around[7],
                around[8],
                around[9],
                around[10],
                around[11],
                around[12],
                around[13],
                around[14],
                around[15],
            ],
            dtype=np.float32,
        )
