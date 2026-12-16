"""Bai tong hop: moi dong cua EXPECT kiem tra kien thuc cua bai hoc nao.
Dang: "1-3 t1a, 4 t1b, ..." (so dong tinh tu 1, phai phu het moi dong cua EXPECT, bai hoc phai nam trong needs).
Dashboard dung de ghi loi so sai vao dung bai hoc (Nhat ky loi). Lech o dong N -> tinh cho bai hoc cua dong N.
"""
MIX_PARTS = {
    "r1x.1": "1-3 t1a, 4 t1b, 5 t1c, 6-7 t1a",
    "r1x.2": "1-2 t1a, 3-4 t1c, 5 t1a, 6-7 t1c",
    "r2x.1": "1-3 t2b, 4 t2a, 5 t2b, 6 t1c",
    "r2x.2": "1 t2b, 2-3 t2a, 4 t2b, 5 t2a",
    "r3x.1": "1-3 t3a, 4 t3b",
    "r3x.2": "1 t3a, 2 t3b, 3 t3a",
    "r4x.1": "1-2 t4a, 3-5 t4b",
    "r4x.2": "1-3 t4a, 4 t4b, 5 t3b, 6 t4b",
    "r5x.1": "1 t4b, 2 t5a, 3 t5b",
    "r6x.1": "1 t5a, 2 t6b",
    "r6x.2": "1-2 t6a, 3 t5b, 4-5 t6a, 6 t5b, 7-8 t6a, 9 t5b, 10 t6a, 11 t6b",
    "r7x.1": "1 t6a, 2 t5a, 3-4 t7a",
    "r8x.1": "1 t8a, 2 t7a, 3 t8a, 4 t8b",
    "r9x.1": "1-2 t9a, 3 t9b, 4 t9a",
    "r10x.1": "1 t10b, 2 t10a, 3 t9a",
    "r11x.1": "1-3 t11a, 4-5 t11b",
    "r12x.1": "1-3 t12a, 4 t12b, 5 t10a",
    "r13x.1": "1 t13a, 2 t13c, 3-4 t13d",
    "r14x.1": "1-2 t14a, 3 t14c",
    "r15x.1": "1-4 t15c, 5 t14b, 6 t15c",
    "r16x.1": "1 t16b, 2-4 t16a, 5 t16b, 6 t16a, 7 t13d",
}
