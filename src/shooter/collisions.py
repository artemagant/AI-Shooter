import pyray as pr

from shooter.map import Map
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
                if part and _bullet and pr.check_collision_recs(_bullet.Rect, part):
                    removed_bullets.append(_bullet)
                    _bullet = None
        for bullet in removed_bullets:
            bullets.remove(bullet)
        return bullets

    def CheckCollisionsOfPlayerLikeAndWalls(self, walls, player, fps) -> PlayerLike:
        for wall in walls:
            if pr.check_collision_recs(player.Rect, wall):
                index = walls.index(wall)
                if index == 0:
                    player.Rect.x = wall.x + player.Speed * 5.5 * 1 / fps
                if index == 1:
                    player.Rect.y = wall.y + player.Speed * 5 * 1 / fps
                if index == 2:
                    player.Rect.y = wall.y - player.Speed * 12 * 1 / fps
                if index == 3:
                    player.Rect.x = wall.x - player.Speed * 12 * 1 / fps
        return player

    def CheckCollisionsOfPlayerLikeAndParts(self, player_like, map, fps) -> PlayerLike:
        dt = 1 / fps
        for i in range(max(len(map.Hitboxes[0]), len(map.Hitboxes[1]), len(map.Hitboxes[2]), len(map.Hitboxes[3]))):
            player_center = player_like.GetCenter()
            player_radius = player_like.GetRadius()
            if len(map.Hitboxes[0]) > i and pr.check_collision_circle_rec(
                player_center, player_radius, map.Hitboxes[0][i]
            ):
                player_like.Rect.x -= player_like.Speed * dt * 2
            if len(map.Hitboxes[2]) > i and pr.check_collision_circle_rec(
                player_center, player_radius, map.Hitboxes[2][i]
            ):
                player_like.Rect.x += player_like.Speed * dt * 2
            if len(map.Hitboxes[1]) > i and pr.check_collision_circle_rec(
                player_center, player_radius, map.Hitboxes[1][i]
            ):
                player_like.Rect.y -= player_like.Speed * dt * 2
            if len(map.Hitboxes[3]) > i and pr.check_collision_circle_rec(
                player_center, player_radius, map.Hitboxes[3][i]
            ):
                player_like.Rect.y += player_like.Speed * dt * 2

            # continue
            # if not debuging:
            #    continue
            # if len(map.Hitboxes[0]) > i:
            #    pr.draw_rectangle_rec(map.Hitboxes[0][i], pr.PINK)
            # if len(map.Hitboxes[2]) > i:
            #    pr.draw_rectangle_rec(map.Hitboxes[2][i], pr.PURPLE)
            # if len(map.Hitboxes[1]) > i:
            #    pr.draw_rectangle_rec(map.Hitboxes[1][i], pr.BLUE)
            # if len(map.Hitboxes[3]) > i:
            #    pr.draw_rectangle_rec(map.Hitboxes[3][i], pr.LIME)
        return player_like

    def CheckCollisionsOfPlayerLikeAndBullets(self, player_like: PlayerLike, bullets, fps: float) -> PlayerLike:
        for bullet in bullets:
            if pr.check_collision_recs(player_like.Rect, bullet.Rect) and player_like.Name != bullet.Name:
                player_like.HP -= bullet.Damage
        return player_like
