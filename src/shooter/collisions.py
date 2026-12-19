import pyray as pr

from shooter.player_like import PlayerLike


class Collisions:
    def CheckCollisionsOfBulletsWithWallsAndParts(self, bullets, walls, map):
        removed_bullets = []
        for _bullet in bullets:
            for wall in walls:
                if _bullet and pr.check_collision_recs(_bullet.Rect, wall):
                    removed_bullets.append(_bullet)
                    _bullet = None
            for part in map.Parts:
                if part and _bullet and pr.check_collision_recs(_bullet.Rect, part.Rect):
                    removed_bullets.append(_bullet)
                    _bullet = None
        for bullet in removed_bullets:
            bullets.remove(bullet)
        return bullets

    def CheckCollisionsOfPlayerLikeAndWalls(self, walls, player) -> PlayerLike:
        for wall in walls:
            if pr.check_collision_circle_rec(player.GetCenter(), player.GetRadius(), wall):
                index = walls.index(wall)
                if index == 0:
                    player.Rect.x = player.Rect.x + 5
                if index == 1:
                    player.Rect.y = player.Rect.y + 5
                if index == 2:
                    player.Rect.y = player.Rect.y - 5
                if index == 3:
                    player.Rect.x = player.Rect.x - 5
        return player

    def CheckCollisionsOfPlayerLikeAndParts(self, player_like, map) -> PlayerLike:
        for i in range(max(len(map.Hitboxes[0]), len(map.Hitboxes[1]), len(map.Hitboxes[2]), len(map.Hitboxes[3]))):
            player_center = player_like.GetCenter()
            player_radius = player_like.GetRadius()
            if len(map.Hitboxes[0]) > i and pr.check_collision_circle_rec(
                player_center, player_radius, map.Hitboxes[0][i]
            ):
                player_like.Rect.x = map.Hitboxes[0][i].x - player_like.Rect.width
            if len(map.Hitboxes[2]) > i and pr.check_collision_circle_rec(
                player_center, player_radius, map.Hitboxes[2][i]
            ):
                player_like.Rect.x = map.Hitboxes[2][i].x + map.Hitboxes[2][i].width
            if len(map.Hitboxes[1]) > i and pr.check_collision_circle_rec(
                player_center, player_radius, map.Hitboxes[1][i]
            ):
                player_like.Rect.y = map.Hitboxes[1][i].y - player_like.Rect.height
            if len(map.Hitboxes[3]) > i and pr.check_collision_circle_rec(
                player_center, player_radius, map.Hitboxes[3][i]
            ):
                player_like.Rect.y = map.Hitboxes[3][i].y + map.Hitboxes[3][i].height
        return player_like

    def CheckCollisionsOfPlayerLikeAndBullets(self, player_like: PlayerLike, bullets):
        removed_bullets = []
        for bullet in bullets:
            if (
                pr.check_collision_circle_rec(player_like.GetCenter(), player_like.GetRadius(), bullet.Rect)
                and player_like.Name != bullet.Name
            ):
                player_like.HP -= bullet.Damage
                if player_like.HP <= 0:
                    player_like.Dead = True
                removed_bullets.append(bullet)
        for bullet in removed_bullets:
            bullets.remove(bullet)

        return player_like, bullets
