import pyray as pr

from .bullet import Bullet
from .entity import Entity


class PlayerLike(Entity):
    def __init__(
        self, rect, speed, color, fps, shooting_couldown, max_hp, damage, bullet_size, bullet_color, bullet_speed
    ) -> None:
        super().__init__(rect, speed, color, fps)
        self.ShootingDirection = pr.vector2_zero()
        self.ShootingCouldown = shooting_couldown
        self.Couldown = 0
        self.MaxHP = max_hp
        self.Damage = damage
        self.BulletSize = bullet_size
        self.BulletColor = bullet_color
        self.BulletSpeed = bullet_speed

    def GetCenter(self):
        return pr.Vector2(self.Rect.x + self.Rect.width / 2, self.Rect.y + self.Rect.height / 2)

    def GetRadius(self):
        return self.Rect.width / 3

    def Shoot(self, direction) -> Bullet | None:
        if self.Couldown <= 0:
            self.Couldown = self.ShootingCouldown
            return Bullet(
                pr.Rectangle(
                    self.Rect.x + self.Rect.width / 2 - self.BulletSize.x / 2,
                    self.Rect.y + self.Rect.height / 2 - self.BulletSize.y / 2,
                    self.BulletSize.x,
                    self.BulletSize.y,
                ),
                self.BulletSpeed,
                self.BulletColor,
                self.FPS,
                direction,
            )
        else:
            self.Couldown -= 1 / self.FPS
