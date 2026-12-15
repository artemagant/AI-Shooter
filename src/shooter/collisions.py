import pyray as pr

from shooter.player import Player


class Collisions:
    def CheckCollisionsOfPartsWithBullets(self, bullets, walls, map):
        removed_bullets = []
        for _bullet in bullets:
            _bullet.Frame()
            _bullet.Draw()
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

    def CheckCollisionsOfPlayerAndWalls(self, walls, player, fps) -> Player:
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

    def CheckCollisionsOfPlayerAndParts(self, player, map, fps) -> Player:
        dt = 1 / fps
        for i in range(max(len(map.Hitboxes[0]), len(map.Hitboxes[1]), len(map.Hitboxes[2]), len(map.Hitboxes[3]))):
            player_center = player.GetCenter()
            player_radius = player.GetRadius()
            if len(map.Hitboxes[0]) > i and pr.check_collision_circle_rec(
                player_center, player_radius, map.Hitboxes[0][i]
            ):
                player.Rect.x -= player.Speed * dt * 2
            if len(map.Hitboxes[2]) > i and pr.check_collision_circle_rec(
                player_center, player_radius, map.Hitboxes[2][i]
            ):
                player.Rect.x += player.Speed * dt * 2
            if len(map.Hitboxes[1]) > i and pr.check_collision_circle_rec(
                player_center, player_radius, map.Hitboxes[1][i]
            ):
                player.Rect.y -= player.Speed * dt * 2
            if len(map.Hitboxes[3]) > i and pr.check_collision_circle_rec(
                player_center, player_radius, map.Hitboxes[3][i]
            ):
                player.Rect.y += player.Speed * dt * 2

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
        return player
