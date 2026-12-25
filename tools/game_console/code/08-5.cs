using System.Text;

const int MauToiDa = 100;
const int SatThuong = 20;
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
string nhap = Console.ReadLine().Trim();
string ten = "";
foreach (char c in nhap)
{
    if (char.IsLetter(c) || c == ' ')
    {
        ten += c;
    }
}
if (ten == "")
{
    ten = "Nguoi la";
}
ten = char.ToUpper(ten[0]) + ten.Substring(1).ToLower();
Console.WriteLine($"Chao {ten}, dem nay se dai day.");

int[] soWalker = { 4, 6, 9 };
int[] soRunner = { 0, 3, 6 };
string[] tenLoai = { "Walker", "Runner" };
char[] kyHieu = { 'W', 'R' };
int[] mauLoai = { 60, 35 };
int[] tocLoai = { 3, 6 };
int[] dapLoai = { 5, 3 };
int[] canLoai = { 10, 6 };
string[] radio = { "SVOOFS EBOH UPJ, HJV WJFO EBO", "USVD UIBOH EFO TBOH NBJ" };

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
        int tongHa = 0;
        var nhatKy = new StringBuilder();
        string vuKhi = "Pistol";
        Console.WriteLine($"Vu khi: {vuKhi}, moi vien {SatThuong} sat thuong.");
        for (int dem = 1; dem <= soWalker.Length; dem++)
        {
            Console.WriteLine();
            Console.WriteLine($"--- DEM {dem}/{soWalker.Length} ---");
            int so = soWalker[dem - 1] + soRunner[dem - 1];
            Console.WriteLine($"{soWalker[dem - 1]} Walker, {soRunner[dem - 1]} Runner dang toi.");
            int[] loaiZ = new int[so];
            int[] mauZ = new int[so];
            int[] cachZ = new int[so];
            for (int i = 0; i < so; i++)
            {
                loaiZ[i] = i < soWalker[dem - 1] ? 0 : 1;
                mauZ[i] = mauLoai[loaiZ[i]];
                cachZ[i] = Math.Min(15, 8 + i);
            }

            int conSong = so;
            while (conSong > 0 && mau > 0)
            {
                Console.WriteLine();
                char[,] san = new char[3, 16];
                for (int hang = 0; hang < 3; hang++)
                {
                    for (int cot = 0; cot < 16; cot++)
                    {
                        san[hang, cot] = '.';
                    }
                }
                for (int i = 0; i < so; i++)
                {
                    if (mauZ[i] > 0)
                    {
                        san[i % 3, cachZ[i]] = kyHieu[loaiZ[i]];
                    }
                }
                for (int hang = 0; hang < 3; hang++)
                {
                    var dong = new StringBuilder();
                    dong.Append(tuong > 0 ? '#' : ' ');
                    for (int cot = 0; cot < 16; cot++)
                    {
                        dong.Append(san[hang, cot]);
                    }
                    Console.WriteLine(dong.ToString());
                }
                for (int i = 0; i < so; i++)
                {
                    if (mauZ[i] > 0)
                    {
                        Console.Write($"{i + 1}.{tenLoai[loaiZ[i]]}({mauZ[i]}) ");
                    }
                }
                Console.WriteLine();
                var thanhMau = new StringBuilder();
                var thanhTuong = new StringBuilder();
                for (int o = 1; o <= 10; o++)
                {
                    thanhMau.Append(mau * 10 >= o * MauToiDa ? '#' : '.');
                    thanhTuong.Append(tuong * 10 >= o * TuongToiDa ? '#' : '.');
                }
                Console.WriteLine($"Mau   [{thanhMau}] {mau}");
                Console.WriteLine($"Tuong [{thanhTuong}] {tuong}");
                Console.WriteLine($"Dan {dan} | Bang gac {bangGac}");
                Console.Write("ban / dau / dao [so] hoac bang: ");
                string[] phan = Console.ReadLine().Trim().ToLower().Split(' ');
                string lenh = phan[0];
                int mucTieu = -1;
                if (phan.Length > 1 && int.TryParse(phan[1], out int soCon) && soCon >= 1 && soCon <= so && mauZ[soCon - 1] > 0)
                {
                    mucTieu = soCon - 1;
                }
                int soDon = 0;
                int tiLe = 100;
                int satThuong = SatThuong;
                if (lenh == "ban")
                {
                    soDon = Math.Min(3, dan);
                    tiLe = 80;
                }
                else if (lenh == "dau")
                {
                    soDon = Math.Min(1, dan);
                    tiLe = 40;
                    satThuong = SatThuong * 3;
                }
                else if (lenh == "bang" && bangGac > 0)
                {
                    bangGac--;
                    mau = Math.Min(MauToiDa, mau + HoiMau);
                    Console.WriteLine($"Bang bo xong, mau {mau}.");
                }
                else if (lenh == "dao")
                {
                    soDon = 1;
                }
                else
                {
                    Console.WriteLine("Ban luong cuong, mat mot luot.");
                }

                for (int don = 1; don <= soDon; don++)
                {
                    int gan = -1;
                    for (int i = 0; i < so; i++)
                    {
                        if (mauZ[i] > 0 && (gan == -1 || cachZ[i] < cachZ[gan]))
                        {
                            gan = i;
                        }
                    }
                    if (mucTieu >= 0 && mauZ[mucTieu] > 0)
                    {
                        gan = mucTieu;
                    }
                    if (gan == -1)
                    {
                        break;
                    }
                    if (lenh == "dao" && cachZ[gan] > 0)
                    {
                        Console.WriteLine("Chua con nao trong tam dao.");
                        break;
                    }
                    if (lenh != "dao")
                    {
                        dan--;
                    }
                    if (xucXac.Next(1, 101) > tiLe)
                    {
                        Console.WriteLine("Truot.");
                        continue;
                    }
                    mauZ[gan] -= satThuong;
                    if (mauZ[gan] > 0)
                    {
                        Console.WriteLine($"Trung {tenLoai[loaiZ[gan]]} so {gan + 1}, con {mauZ[gan]} mau.");
                    }
                    else
                    {
                        conSong--;
                        Console.WriteLine($"{tenLoai[loaiZ[gan]]} so {gan + 1} guc! Con lai {conSong}.");
                    }
                }

                int soDap = 0;
                int soCan = 0;
                for (int i = 0; i < so; i++)
                {
                    if (mauZ[i] <= 0)
                    {
                        continue;
                    }
                    if (cachZ[i] > 0)
                    {
                        cachZ[i] = Math.Max(0, cachZ[i] - tocLoai[loaiZ[i]]);
                    }
                    else if (tuong > 0)
                    {
                        tuong = Math.Max(0, tuong - dapLoai[loaiZ[i]]);
                        soDap++;
                    }
                    else if (soCan < 3)
                    {
                        mau = Math.Max(0, mau - canLoai[loaiZ[i]]);
                        soCan++;
                    }
                }
                if (soDap > 0)
                {
                    Console.WriteLine($"Ram! {soDap} con dap tuong, tuong con {tuong}.");
                }
                if (soCan > 0)
                {
                    Console.WriteLine($"{soCan} con cao ban, mau con {mau}.");
                }
            }

            daHa[dem - 1] = so - conSong;
            tongHa += daHa[dem - 1];
            nhatKy.AppendLine($"Dem {dem}: ha {daHa[dem - 1]}/{so} con, mau {mau}, tuong {tuong}, dan {dan}.");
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
            var banTin = new StringBuilder();
            foreach (char c in radio[dem - 1])
            {
                banTin.Append(char.IsLetter(c) ? (char)(c - 1) : c);
            }
            Console.WriteLine($"Radio nhan ma: {radio[dem - 1]}");
            Console.WriteLine($"Giai ma: {banTin}");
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
        Console.WriteLine("=== NHAT KY ===");
        Console.Write(nhatKy);
        Console.WriteLine($"Tong ha: {string.Join(" + ", daHa)} = {tongHa} con.");
    }
}
