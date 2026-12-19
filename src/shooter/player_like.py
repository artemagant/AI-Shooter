import pyray as pr

from shooter.bullet import Bullet
from shooter.config import Config
from shooter.entity import Entity


class PlayerLike(Entity):
    def __init__(
        self,
        rect=None,
        speed=10.0,
        color=pr.WHITE,
        name="None",
        shooting_cooldown=10.0,
        max_hp=100.0,
        damage=10.0,
        bullet_size=None,
        bullet_color=pr.WHITE,
        bullet_speed=10.0,
    ) -> None:
        super().__init__(rect, speed, color, name)
        self.ShootingDirection = pr.vector2_zero()
        self.ShootingCooldown = shooting_cooldown
        self.Cooldown = 0
        self.MaxHP = max_hp
        self.HP = max_hp
        self.Damage = damage
        if bullet_size:
            self.BulletSize = bullet_size
        else:
            self.BulletSize = pr.Vector2(5, 5)
        self.BulletColor = bullet_color
        self.BulletSpeed = bullet_speed
        self.Dead = False

    def Frame(self) -> None:
        self.Cooldown -= pr.get_frame_time()
        return super().Frame()

    def GetCenter(self):
        return pr.Vector2(self.Rect.x + self.Rect.width / 2, self.Rect.y + self.Rect.height / 2)

    def GetRadius(self):
        return self.Rect.width / 3

    def Shoot(self, direction) -> Bullet | None:
        if self.Cooldown <= 0:
            self.Cooldown = self.ShootingCooldown
            return Bullet(
                pr.Rectangle(
                    self.Rect.x + self.Rect.width / 2 - self.BulletSize.x / 2,
                    self.Rect.y + self.Rect.height / 2 - self.BulletSize.y / 2,
                    self.BulletSize.x,
                    self.BulletSize.y,
                ),
                self.BulletSpeed,
                self.BulletColor,
                self.Name,
                direction,
                self.Damage,
            )

    def Copy(self):
        return PlayerLike(
            pr.Rectangle(self.Rect.x, self.Rect.y, self.Rect.width, self.Rect.height),
            self.Speed,
            self.Color,
            self.Name,
            self.ShootingCooldown,
            self.MaxHP,
            self.Damage,
            self.BulletSize,
            self.BulletColor,
            self.BulletSpeed,
        )

    def Update(self, new: PlayerLike):
        super().Update(new.Copy())
        self.ShootingDirection = new.ShootingDirection
        self.ShootingCooldown = new.ShootingCooldown
        self.Cooldown = new.Cooldown
        self.MaxHP = new.MaxHP
        self.Damage = new.Damage
        self.BulletSize = new.BulletSize
        self.BulletColor = new.BulletColor
        self.BulletSpeed = new.BulletSpeed

    def Draw(self) -> None:
        super().Draw()
        if Config.LoadData(Config())["debugging"]:
            pr.draw_circle_lines_v(self.GetCenter(), self.GetRadius(), pr.PINK)
