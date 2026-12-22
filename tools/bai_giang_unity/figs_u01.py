#!/usr/bin/env python3
"""Hinh SVG cho buoi 1 (Unity: tong quan va setup)."""
from hinh_unity import *


def fig_engine():
    m = "mk-u1eng"
    b = rect(10, 34, 300, 236, PLANE, LINE) + t(160, 22, "Unity làm sẵn cho bạn", 15, AC, weight=700)
    for i, (a, c) in enumerate([("Vẽ hình", "biến khối 3D thành hình trên màn hình"), ("Vật lý", "rơi, va chạm, nảy"), ("Âm thanh", "phát nhạc nền, tiếng động"),
                                ("Nhận phím, chuột", "biết người chơi vừa bấm gì"), ("Xuất game", "ra Windows, Android, web...")]):
        y = 62 + i * 42
        b += f'<circle cx="32" cy="{y - 4}" r="5" fill="{AC}"/>' + t(48, y, a, 14.5, INK, "start", 700) + t(48, y + 17, c, 12.5, MUT, "start")
    b += rect(450, 34, 300, 236, PLANE, LINE) + t(600, 22, "Bạn quyết định", 15, ORG, weight=700)
    for i, (a, c) in enumerate([("Trong game có gì", "nhân vật, địa hình, màn chơi"), ("Luật chơi", "khi nào thắng, thua, được điểm"), ("Cảm giác chơi", "nhảy cao bao nhiêu, chạy nhanh cỡ nào"),
                                ("Code C#", "nối tất cả lại với nhau")]):
        y = 66 + i * 50
        b += f'<circle cx="472" cy="{y - 4}" r="5" fill="{ORG}"/>' + t(488, y, a, 14.5, INK, "start", 700) + t(488, y + 17, c, 12.5, MUT, "start")
    b += arrow(312, 152, 340, 152, m) + arrow(448, 152, 420, 152, m)
    b += rect(342, 112, 76, 80, "var(--accent-soft)", AC, rx=14, sw=2) + t(380, 148, "Game", 17, INK, weight=700) + t(380, 168, "của bạn", 13, INK)
    return svg(760, 282, b, "Unity lo sẵn việc vẽ hình, vật lý, âm thanh, nhận phím và xuất game; bạn quyết định nội dung, luật chơi, cảm giác chơi và viết code C#", m)


def fig_tools():
    m = "mk-u1tool"
    b = ""

    def card(x, y, w, n, name, l1, l2, col):
        s = rect(x, y, w, 96, BG, col, sw=2) + num(x + 24, y + 26, n, col) + t(x + 46, y + 32, name, 16, INK, "start", 700)
        return s + t(x + 16, y + 60, l1, 12.5, MUT, "start") + t(x + 16, y + 79, l2, 12.5, MUT, "start")
    b += card(10, 20, 216, 1, "Unity Hub", "Cài và quản lý các bản Unity,", "tạo và mở project", TEAL)
    b += card(272, 20, 216, 2, "Unity Editor", "Dựng cảnh, gắn script,", "bấm Play để chơi thử", AC)
    b += card(534, 20, 216, 3, "Rider", "Viết code C#,", "báo lỗi gạch đỏ ngay khi gõ", ORG)
    b += arrow(228, 68, 268, 68, m) + arrow(490, 56, 530, 56, m) + arrow(530, 82, 490, 82, m)
    b += t(248, 56, "mở", 12, MUT) + t(510, 46, "mở .cs", 12, MUT) + t(510, 102, "lưu", 12, MUT)
    b += rect(272, 160, 478, 58, PLANE, LINE) + t(511, 184, "Thư mục project (ví dụ HocUnity)", 14.5, INK, weight=700) + t(511, 204, "Unity Editor và Rider cùng mở chung một thư mục này", 12.5, MUT)
    b += path("M380 118L380 156", MUT, m) + path("M642 118L642 156", MUT, m)
    b += rect(10, 160, 216, 58, PLANE, LINE) + t(118, 184, "Tài khoản Unity", 14.5, INK, weight=700) + t(118, 204, "đăng nhập trong Hub, miễn phí", 12.5, MUT) + path("M118 158L118 120", MUT, m)
    return svg(760, 230, b, "Unity Hub mở Unity Editor; Unity Editor mở file cs bằng Rider; Rider lưu file thì Unity Editor nhận code mới; hai chương trình dùng chung thư mục project", m)


def fig_folder():
    m = "mk-u1fol"
    b = rect(10, 10, 270, 236, PLANE, LINE) + t(28, 38, "▾ HocUnity", 15, INK, "start", 700)
    rows = [("Assets", TEAL, "Đồ của bạn: scene, script, hình, âm thanh", "Gần như luôn làm việc ở đây"),
            ("Packages", AC, "Danh sách gói tính năng project đang dùng", "Unity tự ghi khi bạn thêm gói"),
            ("ProjectSettings", ORG, "Các cài đặt trong Edit > Project Settings", "Phải giữ lại khi sao chép project"),
            ("Library", MUT, "Kho tạm Unity tự tạo, rất nặng", "Xóa được, Unity dựng lại khi mở (hơi lâu)")]
    for i, (n, c, d1, d2) in enumerate(rows):
        y = 72 + i * 46
        b += path(f"M38 {y - 26 if i else 46}L38 {y}L52 {y}", LINE, w=1.6)
        b += f'<path d="M56 {y - 9}h9l4 4h15v14h-28z" fill="{c}"/>' + t(94, y + 6, n, 15, INK, "start", 700, True)
        b += path(f"M{100 + len(n) * 9.2:.0f} {y}L296 {y}", LINE, m, 1.5, True)
        b += t(306, y - 2, d1, 14, INK, "start", 600) + t(306, y + 17, d2, 12.5, MUT, "start")
    return svg(760, 256, b, "Bốn thư mục trong project Unity: Assets là đồ của bạn, Packages là gói tính năng, ProjectSettings là cài đặt, Library là kho tạm", m)


def _editor(cid, play=False, nums=True):
    """Man hinh Unity Editor don gian hoa, 760 x 440."""
    b = rect(4, 4, 752, 432, PLANE, INK, rx=8, sw=1.4)
    if play:
        b += f'<rect x="5" y="5" width="750" height="430" rx="8" fill="{ORG}" opacity=".13"/>'
    b += t(18, 25, "File   Edit   Assets   GameObject   Component   Window   Help", 12, MUT, "start", 500, extra='xml:space="preserve"')
    b += rect(328, 32, 104, 26, BG, AC if play else LINE, rx=6, sw=2 if play else 1)
    b += tri(344, 39, 13, AC if play else INK) + f'<path d="M376 39v12M382 39v12" stroke="{INK}" stroke-width="3"/>' + tri(404, 39, 12, INK) + f'<path d="M417 39v12" stroke="{INK}" stroke-width="2.5"/>'
    b += win(12, 66, 150, 214, "Hierarchy")
    for i, (n, on) in enumerate([("SampleScene", 0), ("Main Camera", 0), ("Directional Light", 0), ("KhoiHop", 0), ("BatDau", 1)]):
        y = 110 + i * 24
        if on: b += f'<rect x="16" y="{y - 15}" width="142" height="21" rx="4" fill="var(--accent-soft)"/>'
        b += t(20 if i == 0 else 36, y, ("▾ " if i == 0 else "") + n, 12, AC if on else INK, "start", 700 if on or i == 0 else 500)
    b += win(168, 66, 390, 214, "Game" if play else "Scene", True)
    c = Cam(363, 214, 38)
    b += scene_view(cid, 169, 91, 388, 188, c.ground(3) + c.shadow(.2, .1) + c.cube(ry=20, col=(240, 240, 240)))
    b += win(564, 66, 184, 214, "Inspector")
    b += t(576, 110, "☑ BatDau", 13, INK, "start", 700)
    b += t(576, 134, "▾ Transform", 12, INK, "start", 700)
    for i, (l, v) in enumerate([("Position", "0  0  0"), ("Rotation", "0  0  0"), ("Scale", "1  1  1")]):
        b += field(584, 142 + i * 24, 154, l, v)
    b += f'<path d="M566 220H746" stroke="{LINE}"/>' + t(576, 240, "▾ Xin Chao (Script)", 12, INK, "start", 700) + field(584, 248, 154, "Script", "XinChao")
    b += win(12, 286, 370, 142, "Project")
    b += t(24, 332, "▾ Assets", 12, INK, "start", 700) + t(40, 354, "Scenes", 12, INK, "start") + t(40, 376, "Scripts", 12, AC, "start", 700)
    b += f'<path d="M120 311V427" stroke="{LINE}"/>' + rect(146, 326, 52, 52, BG, TEAL, rx=6) + t(172, 358, "C#", 17, TEAL, weight=700, mono=True) + t(172, 396, "XinChao", 12, INK)
    b += win(388, 286, 360, 142, "Console", play)
    if play:
        b += t(402, 334, "[19:45:02] Xin chao Unity", 12.5, INK, "start", 600, True) + t(402, 353, "UnityEngine.Debug:Log (object)", 11.5, MUT, "start", 400, True)
    elif not nums:
        b += t(402, 334, "(chưa có gì)", 12.5, MUT, "start")
    if nums:
        for n, x, y in ((1, 142, 82), (2, 538, 82), (3, 728, 82), (4, 362, 302), (5, 728, 302), (6, 450, 45)):
            b += num(x, y, n, ORG)
    return b


def fig_editor():
    return svg(760, 440, _editor("cl-u1a"), "Màn hình Unity: Hierarchy bên trái, Scene ở giữa, Inspector bên phải, Project và Console ở dưới, nút Play ở trên cùng", "mk-u1ed")


def fig_edit_mode():
    return svg(760, 440, _editor("cl-u1b", False, False), "Unity khi chưa bấm Play: cửa sổ Scene đang mở, Console trống", "mk-u1em")


def fig_play_mode():
    return svg(760, 440, _editor("cl-u1c", True, False), "Unity khi đang Play: nút Play sáng xanh, giao diện ngả màu, cửa sổ Game hiện ra, Console có dòng Xin chao Unity", "mk-u1pm")


def fig_loop():
    m = "mk-u1loop"
    st = [("Sửa code", "trong Rider", ORG), ("Lưu", "Ctrl + S", ORG), ("Unity biên dịch", "chờ vài giây", AC), ("Bấm Play", "xem cửa sổ Game", AC), ("Đọc Console", "đúng ý chưa?", TEAL)]
    b = ""
    for i, (a, c, col) in enumerate(st):
        x = 8 + i * 151
        b += rect(x, 24, 132, 78, BG, col, sw=2) + num(x + 66, 24, i + 1, col) + t(x + 66, 62, a, 14.5, INK, weight=700)
        b += t(x + 66, 84, c, 11.5, MUT)
        if i < 4: b += arrow(x + 133, 64, x + 149, 64, m)
    b += path("M678 104C678 150 74 150 74 108", MUT, m, dash=True) + t(376, 160, "Chưa đúng thì tắt Play rồi sửa tiếp", 13, MUT, weight=600)
    return svg(760, 172, b, "Vòng làm việc: sửa code, lưu, Unity biên dịch, bấm Play, đọc Console, chưa đúng thì tắt Play và sửa tiếp", m)


FIGS = dict(engine=fig_engine, tools=fig_tools, folder=fig_folder, editor=fig_editor, edit_mode=fig_edit_mode, play_mode=fig_play_mode, loop=fig_loop)
