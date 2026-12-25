const int MauToiDa = 100;
const int SatThuong = 20;
const int BangDan = 12;
const int MauWalker = 60;
const int SoWalker = 8;
const int MauRunner = 35;
const int TuongToiDa = 200;
const int HoiMau = 25;
const int ApMoiNgay = 12;
const int DanMoiAp = 4;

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
        int dem = 1;
        int tuong = TuongToiDa;
        string vuKhi = "Pistol";
        Console.WriteLine($"Vu khi: {vuKhi}, moi vien {SatThuong} sat thuong.");
        int tongMau = SoWalker * MauWalker;
        int danCan = tongMau / SatThuong;
        Console.WriteLine($"Du bao: {SoWalker} Walker, tong {tongMau} mau, can {danCan} vien.");
        Console.WriteLine($"Ban co {dan} vien = {dan / BangDan} bang day va {dan % BangDan} vien le.");
        double phatRunner = Math.Ceiling((double)MauRunner / SatThuong);
        Console.WriteLine($"Meo: Runner {MauRunner} mau, can {phatRunner} phat moi guc.");
        Console.WriteLine();
        Console.WriteLine($"--- DEM {dem} ---");
        string tenZombie = "Walker";
        int mauZombie = MauWalker;
        Console.WriteLine($"{tenZombie} xuat hien, {mauZombie} mau.");
        int cach = 12;
        while (mauZombie > 0 && mau > 0)
        {
            Console.WriteLine($"Walker {mauZombie} mau, cach {cach} m | Tuong {tuong} | Mau {mau} | Dan {dan}");
            Console.Write("1. Ban 3 vien  2. Nham dau: ");
            string lenh = Console.ReadLine();
            if (lenh == "1")
            {
                for (int vien = 1; vien <= 3; vien++)
                {
                    if (dan == 0 || mauZombie <= 0)
                    {
                        break;
                    }
                    dan--;
                    if (xucXac.Next(1, 101) > 80)
                    {
                        Console.WriteLine("Truot.");
                        continue;
                    }
                    mauZombie -= SatThuong;
                    Console.WriteLine("Trung!");
                }
            }
            else if (lenh == "2" && dan > 0)
            {
                dan--;
                if (xucXac.Next(1, 101) <= 40)
                {
                    mauZombie = 0;
                    Console.WriteLine("Trung dau!");
                }
                else
                {
                    Console.WriteLine("Truot dau.");
                }
            }
            else
            {
                Console.WriteLine("Ban luong cuong, mat mot luot.");
            }

            if (mauZombie > 0)
            {
                if (cach > 0)
                {
                    cach = Math.Max(0, cach - 3);
                }
                else if (tuong > 0)
                {
                    tuong = Math.Max(0, tuong - 5);
                    Console.WriteLine("Ram! Walker dap tuong.");
                }
                else
                {
                    mau = Math.Max(0, mau - 10);
                    Console.WriteLine("Walker cao trung ban!");
                }
            }
        }

        Console.WriteLine($"{tenZombie} guc! {ten} song sot qua dem {dem}.");
        if (mau < MauToiDa)
        {
            mau = Math.Min(MauToiDa, mau + HoiMau);
            Console.WriteLine($"Ban bang bo, mau {mau}/{MauToiDa}.");
        }
        Console.WriteLine($"Con {dan} vien = {dan / BangDan} bang day va {dan % BangDan} vien le.");
        int phanTramTuong = tuong * 100 / TuongToiDa;
        Console.WriteLine($"Tuong con {phanTramTuong}%.");
        dem++;
        Console.WriteLine($"Mau: {mau}/{MauToiDa}\tDan: {dan}\tDem: {dem}");

        Console.WriteLine();
        Console.WriteLine($"--- SANG NGAY {dem} ---");
        Console.WriteLine($"Ban co {ApMoiNgay} diem hanh dong (AP).");
        Console.Write("Danh may AP di tim dan? ");
        bool hieu = int.TryParse(Console.ReadLine(), out int apTim);
        if (!hieu || apTim < 0 || apTim > ApMoiNgay)
        {
            apTim = 0;
            Console.WriteLine("Khong hop le, tinh la 0 AP.");
        }
        dan += apTim * DanMoiAp;
        Console.WriteLine($"Tim duoc {apTim * DanMoiAp} vien, dan: {dan}.");
        Console.Write("Danh may AP sua tuong? ");
        hieu = int.TryParse(Console.ReadLine(), out int apSua);
        if (!hieu || apSua < 0 || apSua > ApMoiNgay - apTim)
        {
            apSua = 0;
            Console.WriteLine("Khong hop le, tinh la 0 AP.");
        }
        tuong = Math.Min(TuongToiDa, tuong + apSua * 100);
        int apNghi = ApMoiNgay - apTim - apSua;
        mau = Math.Min(MauToiDa, mau + apNghi * HoiMau);
        Console.WriteLine($"Con {apNghi} AP de nghi.");

        Console.WriteLine();
        Console.WriteLine("+--------+---------+");
        Console.WriteLine($"| Mau    | {mau,7} |");
        Console.WriteLine($"| Dan    | {dan,7} |");
        Console.WriteLine($"| Tuong  | {(double)tuong / TuongToiDa,7:P0} |");
        Console.WriteLine("+--------+---------+");

        string tinhTrang = "Nguy kich";
        if (mau >= 70)
        {
            tinhTrang = "Khoe";
        }
        else if (mau >= 30)
        {
            tinhTrang = "Bi thuong";
        }
        string cachChoi = apNghi switch
        {
            0 => "Lam viec khong nghi",
            1 or 2 => "Can bang",
            _ => "Giu suc"
        };
        string loiKhuyen = dan < danCan ? "Dan con it, dem sau de guy." : "Du dan cho dem sau.";
        Console.WriteLine($"Tinh trang: {tinhTrang}. Cach choi: {cachChoi}.");
        Console.WriteLine(loiKhuyen);
    }
}
