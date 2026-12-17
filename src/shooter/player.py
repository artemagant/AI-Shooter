import pyray as pr


class Player:
    def GetDirection(self) -> pr.Vector2:
        direction = pr.Vector2(0, 0)
        if pr.is_key_down(pr.KeyboardKey.KEY_A):
            direction.x -= 1
        if pr.is_key_down(pr.KeyboardKey.KEY_D):
            direction.x += 1
        if pr.is_key_down(pr.KeyboardKey.KEY_W):
            direction.y -= 1
        if pr.is_key_down(pr.KeyboardKey.KEY_S):
            direction.y += 1
        if pr.vector2_length(direction) > 1:
            direction = pr.vector2_normalize(direction)
        return direction

    def GetShootingDirection(self) -> pr.Vector2:
        shooting_direction = pr.Vector2(0, 0)
        if pr.is_key_down(pr.KeyboardKey.KEY_LEFT):
            shooting_direction.x -= 1
        if pr.is_key_down(pr.KeyboardKey.KEY_RIGHT):
            shooting_direction.x += 1
        if pr.is_key_down(pr.KeyboardKey.KEY_UP):
            shooting_direction.y -= 1
        if pr.is_key_down(pr.KeyboardKey.KEY_DOWN):
            shooting_direction.y += 1
        if pr.vector2_length(shooting_direction) > 0:
            shooting_direction = pr.vector2_normalize(shooting_direction)
        return shooting_direction

    def GetIsShooting(self, shooting_direction) -> bool:
        is_shooting = False
        if shooting_direction.x != 0 or shooting_direction.y != 0:
            is_shooting = True
        return is_shooting
