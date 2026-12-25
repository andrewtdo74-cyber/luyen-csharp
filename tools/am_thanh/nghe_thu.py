"""Ghep tieng dong va nhac thanh hai doan canh game de nghe thu: ban ngay di loot, ban dem giu wall."""
import numpy as np
from tong_hop import mau


def canh_ngay(b):
    """b: ten -> mang am. Tra ve (nhac, cac tieng, dai) cua canh ban ngay."""
    s = [("footstep_%d" % (i % 4 + 1), .5 + .36 * i, .9) for i in range(9)]
    s += [("ui_confirm", 4.1, 1), ("door_open", 4.7, 1), ("zombie_sleep", 6.0, 1), ("zombie_sleep", 9.6, 1), ("container_open", 6.6, 1), ("container_search", 7.5, 1), ("item_pickup", 9.9, 1), ("item_pickup", 10.4, 1)]
    s += [("footstep_%d" % (i % 4 + 1), 11.2 + .38 * i, .8) for i in range(4)]
    s += [("zombie_walker_groan_1", 12.4, 1), ("knife_swing_1", 14.0, 1), ("melee_hit_1", 14.08, 1), ("zombie_walker_hurt_2", 14.12, 1), ("knife_swing_2", 14.6, 1), ("melee_hit_2", 14.68, 1), ("knife_swing_1", 15.2, 1), ("melee_hit_3", 15.28, 1), ("zombie_walker_death_1", 15.34, 1)]
    s += [("loot_tick", 17 + i, 1) for i in range(4)] + [("footstep_%d" % (i % 4 + 1), 17.6 + .3 * i, 1) for i in range(9)]
    s += [("door_open", 20.4, 1), ("dusk_warning", 22.2, 1)]
    return "music_day", s, 28


def canh_dem(b):
    s = [("zombie_walker_groan_3", .4, .8), ("zombie_walker_groan_2", 2.0, 1), ("pistol_shoot_1", 3.4, 1), ("bullet_hit_1", 3.44, 1), ("zombie_walker_hurt_1", 3.46, 1), ("pistol_shoot_2", 3.9, 1), ("bullet_hit_2", 3.94, 1),
         ("pistol_shoot_3", 4.35, 1), ("bullet_hit_3", 4.39, 1), ("zombie_walker_death_2", 4.42, 1), ("zombie_walker_attack_1", 6.1, 1), ("wall_wood_hit_1", 6.4, 1), ("wall_wood_hit_3", 7.3, 1), ("pistol_shoot_2", 7.6, 1), ("gun_empty", 8.0, 1),
         ("pistol_reload", 8.3, 1), ("zombie_runner_scream_1", 9.4, 1), ("zombie_walker_attack_2", 9.9, 1), ("wall_wood_hit_2", 10.2, 1), ("shotgun_shoot_1", 11.0, 1), ("bullet_hit_1", 11.04, 1), ("zombie_runner_death", 11.1, 1), ("wall_wood_crack", 12.4, 1),
         ("trap_bear_snap", 13.3, 1), ("zombie_walker_groan_1", 13.6, 1), ("zombie_tank_roar", 14.8, 1)]
    s += [("zombie_tank_step_%d" % (i % 2 + 1), 16.6 + .75 * i, 1) for i in range(5)] + [("shotgun_shoot_2", 17.2, 1), ("zombie_tank_hurt", 17.3, 1), ("shotgun_shoot_1", 18.3, 1), ("zombie_tank_attack", 19.9, 1), ("wall_wood_hit_3", 20.36, 1), ("zombie_tank_attack", 21.4, 1), ("wall_wood_break", 21.86, 1),
          ("player_hurt_1", 23.0, 1), ("shotgun_shoot_2", 23.6, 1), ("zombie_tank_death", 23.8, 1), ("night_win", 26.6, 1)]
    return "music_night", s, 31.5


def ghep(canh, b, tu_o, bot=.5):
    """tu_o: bat dau nhac tu giay nao. bot: Volume cua nhac, trang Game cua toi cung khuyen de 0,5."""
    nhac, s, T = canh(b); n = mau(T); m = b[nhac]; y = np.roll(m, -mau(tu_o), 0)[:n] * bot
    for ten, t, g in s:
        x = b[ten]; i = mau(t); k = min(len(x), n - i); y[i:i + k] += g * x[:k, None]
    w = np.minimum(1, np.minimum(np.arange(n) / mau(.4), (n - 1 - np.arange(n)) / mau(1.8)))
    return y * w[:, None]
