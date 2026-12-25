const int MauToiDa = 100;
const int SatThuong = 20;
const int MauWalker = 60;
const int TuongToiDa = 200;
const int HoiMau = 25;
const int ApMoiNgay = 12;
const int DanMoiAp = 4;
const int SuaMoiAp = 25;
const int NghiMoiAp = 10;
const int DanThuong = 12;

Console.WriteLine("====================================");
Console.WriteLine("        ZOMBIE TOWN SURVIVAL");
Console.WriteLine("====================================");
Console.WriteLine();
Console.WriteLine("  (x_x)     (x_x)     (x_x)");
Console.WriteLine("  /|_|\\     /|_|\\     /|_|\\");
Console.WriteLine("   / \\       / \\       / \\");
Console.WriteLine();
Console.Write("Radio: ");
Console.WriteLine("\"Khoa cua lai. Chung dang toi!\"");
Console.WriteLine();
Console.Write("Ten nguoi song sot: ");
string ten = Console.ReadLine();
Console.WriteLine($"Chao {ten}, dem nay se dai day.");

int[] soWalker = { 4, 8, 12 };

Random xucXac = new Random(7);
string chon = "";
while (chon != "0")
{
    Console.WriteLine();
    Console.WriteLine("1. Choi");
    Console.WriteLine("2. Huong dan");
    Console.WriteLine("0. Thoat");
    Console.Write("Chon: ");
    chon = Console.ReadLine();
    switch (chon)
    {
        case "1":
            Console.WriteLine("Vao game...");
            break;
        case "2":
            Console.WriteLine("Ban ngay chia 12 AP: tim dan, sua tuong, nghi.");
            Console.WriteLine("Ban dem giu tuong va song sot toi sang.");
            break;
        case "0":
            Console.WriteLine("Hen gap lai.");
            break;
        default:
            Console.WriteLine("Khong co lua chon nay.");
            break;
    }

    if (chon == "1")
    {
        int mau = MauToiDa;
        int dan = 36;
        int tuong = TuongToiDa;
        int bangGac = 2;
        int[] daHa = new int[soWalker.Length];
        string vuKhi = "Pistol";
        Console.WriteLine($"Vu khi: {vuKhi}, moi vien {SatThuong} sat thuong.");
        for (int dem = 1; dem <= soWalker.Length; dem++)
        {
            Console.WriteLine();
            Console.WriteLine($"--- DEM {dem}/{soWalker.Length} ---");
            int soZombie = soWalker[dem - 1];
            int mauDau = MauWalker;
            int cach = 12;
            while (soZombie > 0 && mau > 0)
            {
                Console.WriteLine();
                Console.WriteLine($"{soZombie} Walker, cach {cach} m, con dau {mauDau} mau");
                Console.WriteLine($"Mau {mau} | Tuong {tuong} | Dan {dan} | Bang gac {bangGac}");
                Console.Write("1. Ban 3 vien  2. Nham dau  3. Bang bo  4. Dam dao: ");
                string lenh = Console.ReadLine();
                if (lenh == "1")
                {
                    for (int vien = 1; vien <= 3; vien++)
                    {
                        if (dan == 0 || soZombie == 0)
                        {
                            break;
                        }
                        dan--;
                        if (xucXac.Next(1, 101) > 80)
                        {
                            Console.WriteLine("Truot.");
                            continue;
                        }
                        mauDau -= SatThuong;
                        Console.WriteLine("Trung!");
                        if (mauDau <= 0)
                        {
                            soZombie--;
                            mauDau = MauWalker;
                            Console.WriteLine($"Mot Walker guc, con {soZombie}.");
                        }
                    }
                }
                else if (lenh == "2" && dan > 0)
                {
                    dan--;
                    if (xucXac.Next(1, 101) <= 40)
                    {
                        soZombie--;
                        mauDau = MauWalker;
                        Console.WriteLine($"Trung dau! Con {soZombie} Walker.");
                    }
                    else
                    {
                        Console.WriteLine("Truot dau.");
                    }
                }
                else if (lenh == "3" && bangGac > 0)
                {
                    bangGac--;
                    mau = Math.Min(MauToiDa, mau + HoiMau);
                    Console.WriteLine($"Bang bo xong, mau {mau}.");
                }
                else if (lenh == "4" && cach == 0)
                {
                    mauDau -= SatThuong;
                    Console.WriteLine("Dam trung con dung dau.");
                    if (mauDau <= 0)
                    {
                        soZombie--;
                        mauDau = MauWalker;
                        Console.WriteLine($"Mot Walker guc, con {soZombie}.");
                    }
                }
                else
                {
                    Console.WriteLine("Ban luong cuong, mat mot luot.");
                }

                if (soZombie == 0)
                {
                    break;
                }
                if (cach > 0)
                {
                    cach = Math.Max(0, cach - 3);
                }
                else if (tuong > 0)
                {
                    tuong = Math.Max(0, tuong - soZombie * 5);
                    Console.WriteLine($"Ram! {soZombie} con dap tuong, tuong con {tuong}.");
                }
                else
                {
                    int soCon = Math.Min(3, soZombie);
                    mau = Math.Max(0, mau - soCon * 10);
                    Console.WriteLine($"{soCon} con cao ban, mau con {mau}.");
                }
            }

            daHa[dem - 1] = soWalker[dem - 1] - soZombie;
            Console.WriteLine();
            if (mau == 0)
            {
                Console.WriteLine($"{ten} guc nga trong dem {dem}. THUA CUOC.");
                break;
            }
            Console.WriteLine($"{ten} song sot qua dem {dem}!");
            dan += DanThuong;
            Console.WriteLine($"Nhat duoc {DanThuong} vien dan, dan: {dan}.");
            if (dem == soWalker.Length)
            {
                Console.WriteLine("Truc thang toi roi. BAN DA THANG!");
                break;
            }

            Console.WriteLine();
            Console.WriteLine($"--- SANG NGAY {dem + 1} ---");
            Console.WriteLine($"Ban co {ApMoiNgay} diem hanh dong (AP). Mau {mau}, tuong {tuong}.");
            int apTim;
            Console.Write($"Danh may AP di tim dan (0-{ApMoiNgay})? ");
            while (!int.TryParse(Console.ReadLine(), out apTim) || apTim < 0 || apTim > ApMoiNgay)
            {
                Console.Write("Nhap lai: ");
            }
            dan += apTim * DanMoiAp;
            int apSua;
            Console.Write($"Danh may AP sua tuong (0-{ApMoiNgay - apTim})? ");
            while (!int.TryParse(Console.ReadLine(), out apSua) || apSua < 0 || apSua > ApMoiNgay - apTim)
            {
                Console.Write("Nhap lai: ");
            }
            tuong = Math.Min(TuongToiDa, tuong + apSua * SuaMoiAp);
            int apNghi = ApMoiNgay - apTim - apSua;
            mau = Math.Min(MauToiDa, mau + apNghi * NghiMoiAp);
            Console.WriteLine($"Dan {dan}, tuong {tuong}, mau {mau}.");
        }

        Console.WriteLine();
        int tongHa = 0;
        for (int i = 0; i < daHa.Length; i++)
        {
            Console.WriteLine($"Dem {i + 1}: ha {daHa[i]} con");
            tongHa += daHa[i];
        }
        Console.WriteLine($"Tong cong {tongHa} con.");
    }
}
