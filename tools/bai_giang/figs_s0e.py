"""Hinh cho bai s0e (Dong va tu mo lai project)."""
from hinh_chung import *


def fig_welcome():
    m = "mk-s0e1"
    b = rect(10, 10, 740, 230, PLANE, INK, sw=1.4)
    b += t(30, 38, "Welcome to JetBrains Rider  (hình minh họa đơn giản)", 13, MUT, "start", 600)
    b += rect(26, 52, 260, 172, BG)
    b += t(40, 76, "Gần đây (Recent)", 12.5, MUT, "start", 600)
    b += rect(34, 88, 244, 46, "var(--accent-soft)", AC, rx=8, sw=1.8)
    b += t(48, 108, "HocCSharp", 14.5, AC, "start", 700)
    b += t(48, 125, "D:\\HocCSharp", 11.5, MUT, "start", 400, True)
    b += t(48, 160, "ProjectCu", 13.5, MUT, "start", 500)
    b += num(300, 111, 1, ORG)
    for i, lab in enumerate(["New Solution", "Open", "Get from VCS"]):
        x = 330 + i * 140
        b += rect(x, 60, 128, 36, BG, AC if lab == "Open" else LINE, rx=8, sw=1.6 if lab == "Open" else 1.2)
        b += t(x + 64, 83, lab, 13, AC if lab == "Open" else INK, weight=600)
    b += lines(330, 128, ["① Thấy HocCSharp trong danh sách: bấm vào là mở."], 13, INK)
    b += lines(330, 164, ["Không thấy? Bấm Open, tìm tới thư mục đã chọn ở ô Location", "(ví dụ D:\\HocCSharp), chọn file HocCSharp.sln rồi bấm OK."], 13, MUT)
    return svg(760, 250, b, "Màn hình chào của Rider: danh sách project gần đây có HocCSharp, bấm vào để mở; hoặc bấm Open để tìm thư mục", m)


def fig_disk():
    m = "mk-s0e2"
    b = rect(10, 10, 420, 220, BG, INK, sw=1.4)
    b += t(26, 36, "Trên ổ đĩa (File Explorer của Windows)", 13, MUT, "start", 600)
    rows = [("📁 D:\\HocCSharp", 0, INK, 700, ""), ("📄 HocCSharp.sln", 1, AC, 700, "← file solution, mở bằng Rider"),
            ("📁 HocCSharp", 1, INK, 600, ""), ("📄 Program.cs", 2, AC, 700, "← code của bạn"),
            ("📄 HocCSharp.csproj", 2, MUT, 400, ""), ("📁 bin, obj", 2, MUT, 400, "← Rider tự tạo khi chạy")]
    for i, (s, ind, c, w, note) in enumerate(rows):
        y = 66 + i * 27
        b += t(30 + ind * 24, y, s, 13.5, c, "start", w)
        if note:
            b += t(450, y, note, 12.5, c if c != INK else MUT, "start", 600)
    b += t(380, 250, "Đừng xóa hay đổi tên các file này bằng tay. Mọi việc làm trong Rider là đủ.", 12.5, MUT)
    return svg(760, 262, b, "Cấu trúc thư mục trên ổ đĩa: HocCSharp.sln, thư mục HocCSharp chứa Program.cs, file csproj, thư mục bin và obj", m)


def fig_flow():
    m = "mk-s0e3"
    b = ""
    steps = [("Đọc đề", "trên dashboard", INK), ("Viết + chạy", "trong Rider", AC), ("Sao chép code", "Ctrl + A, Ctrl + C", ORG), ("Dán vào dashboard", "Ctrl + V, lưu bài", TEAL)]
    for i, (h, sub, c) in enumerate(steps):
        x = 10 + i * 190
        b += rect(x, 20, 170, 80, BG, c, sw=2)
        b += t(x + 85, 54, h, 14.5, c, weight=700)
        b += t(x + 85, 78, sub, 12.5, MUT)
        if i < 3:
            b += arrow(x + 172, 60, x + 188, 60, m)
    return svg(760, 112, b, "Quy trình làm bài: đọc đề trên dashboard, viết và chạy trong Rider, sao chép code, dán vào dashboard", m)


FIGS = dict(welcome=fig_welcome, disk=fig_disk, flow=fig_flow)
