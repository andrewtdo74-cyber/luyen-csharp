using System.Text;

const int MauToiDa = 100;
const int SatThuong = 20;
const int TuongToiDa = 200;
const int HoiMau = 25;
const int ApMoiNgay = 12;
const int SuaMoiAp = 50;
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
string ten = LamSachTen(Console.ReadLine());
Console.WriteLine($"Chao {ten}, dem nay se dai day.");

int[] soWalker = { 4, 6, 8, 10, 12 };
int[] soRunner = { 0, 3, 4, 6, 8 };
var apDiaDiem = new Dictionary<string, int>
{
    ["sieuthi"] = 2,
    ["nhatho"] = 2,
    ["dungcu"] = 3,
    ["sung"] = 4,
    ["canhsat"] = 5
};
string[] tenLoai = { "Walker", "Runner" };
int[] mauLoai = { 60, 35 };
string[] radio = { "SVOOFS EBOH UPJ, HJV WJFO EBO", "DBOI TBU DPO SBU OIJFV EBO", "DIVOH EBOH LFP UPJ SBU EPOH", "USVD UIBOH EFO TBOH NBJ" };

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
            Console.WriteLine("Ban ngay co 12 AP: di luc do, sua tuong (2 go), nghi.");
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
        int tuong = TuongToiDa;
        var kho = new Dictionary<string, int>
        {
            ["dan"] = 36,
            ["bang gac"] = 2,
            ["go"] = 4,
            ["do an"] = 0
        };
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
            var loaiZ = new List<int>();
            var mauZ = new List<int>();
            var cachZ = new List<int>();
            var hangZ = new List<int>();
            var hangCho = new Queue<int>();
            for (int i = 0; i < soWalker[dem - 1]; i++)
            {
                hangCho.Enqueue(0);
                if (i < soRunner[dem - 1])
                {
                    hangCho.Enqueue(1);
                }
            }

            DemNguoc(3);
            int stt = 0;
            while ((mauZ.Count > 0 || hangCho.Count > 0) && mau > 0)
            {
                int soMoi = stt == 0 ? 3 : 2;
                while (soMoi > 0 && hangCho.Count > 0)
                {
                    int loai = hangCho.Dequeue();
                    loaiZ.Add(loai);
                    mauZ.Add(mauLoai[loai]);
                    cachZ.Add(12 + soMoi);
                    hangZ.Add(stt % 3);
                    stt++;
                    soMoi--;
                }

                Console.WriteLine();
                VeSan(hangZ, cachZ, loaiZ, tuong > 0);
                for (int i = 0; i < mauZ.Count; i++)
                {
                    Console.Write($"{i + 1}.{tenLoai[loaiZ[i]]}({mauZ[i]}) ");
                }
                Console.WriteLine($"| sap toi: {hangCho.Count}");
                Console.WriteLine($"Mau   {ThanhMau(mau, MauToiDa)}");
                Console.WriteLine($"Tuong {ThanhMau(tuong, TuongToiDa)}");
                XemKho(kho);
                Console.Write("ban / dau / dao [so] hoac bang: ");
                string lenh = DocLenh(Console.ReadLine(), out int mucTieu);
                int soDon = 0;
                int tiLe = 100;
                int satThuong = SatThuong;
                if (lenh == "ban")
                {
                    soDon = Math.Min(3, kho["dan"]);
                    tiLe = 80;
                }
                else if (lenh == "dau")
                {
                    soDon = Math.Min(1, kho["dan"]);
                    tiLe = 40;
                    satThuong = SatThuong * 3;
                }
                else if (lenh == "bang" && kho["bang gac"] > 0)
                {
                    kho["bang gac"]--;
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
                    int gan = TimGanNhat(cachZ);
                    if (mucTieu >= 1 && mucTieu <= mauZ.Count)
                    {
                        gan = mucTieu - 1;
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
                        kho["dan"]--;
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
                        Console.WriteLine($"{tenLoai[loaiZ[gan]]} so {gan + 1} guc! Con lai {mauZ.Count - 1 + hangCho.Count}.");
                        loaiZ.RemoveAt(gan);
                        mauZ.RemoveAt(gan);
                        cachZ.RemoveAt(gan);
                        hangZ.RemoveAt(gan);
                        mucTieu = 0;
                    }
                }

                BayTien(cachZ, loaiZ, ref mau, ref tuong);
            }

            daHa[dem - 1] = so - mauZ.Count - hangCho.Count;
            tongHa += daHa[dem - 1];
            nhatKy.AppendLine($"Dem {dem}: ha {daHa[dem - 1]}/{so} con, mau {mau}, tuong {tuong}, dan {kho["dan"]}.");
            Console.WriteLine();
            if (mau == 0)
            {
                Console.WriteLine($"{ten} guc nga trong dem {dem}. THUA CUOC.");
                break;
            }
            Console.WriteLine($"{ten} song sot qua dem {dem}!");
            kho["dan"] += DanThuong;
            Console.WriteLine($"Nhat duoc {DanThuong} vien dan, dan: {kho["dan"]}.");
            if (dem == soWalker.Length)
            {
                Console.WriteLine("Truc thang toi roi. BAN DA THANG!");
                break;
            }

            Console.WriteLine();
            Console.WriteLine($"--- SANG NGAY {dem + 1} ---");
            Console.WriteLine($"Radio nhan ma: {radio[dem - 1]}");
            Console.WriteLine($"Giai ma: {GiaiMa(radio[dem - 1])}");
            var daLuc = new HashSet<string>();
            int ap = ApMoiNgay;
            while (ap > 0)
            {
                Console.WriteLine();
                Console.WriteLine($"AP {ap} | Mau {mau} | Tuong {tuong}");
                XemKho(kho);
                Console.Write("di <noi> / sua / nghi / an / xong: ");
                string[] phan = Console.ReadLine().Trim().ToLower().Split(' ');
                if (phan[0] == "di" && phan.Length > 1 && apDiaDiem.TryGetValue(phan[1], out int gia))
                {
                    if (gia > ap)
                    {
                        Console.WriteLine($"Can {gia} AP, khong du.");
                        continue;
                    }
                    if (!daLuc.Add(phan[1]))
                    {
                        Console.WriteLine("Hom nay luc noi nay roi.");
                        continue;
                    }
                    ap -= gia;
                    LucDo(phan[1], kho, xucXac);
                }
                else if (phan[0] == "sua" && kho["go"] >= 2)
                {
                    ap--;
                    kho["go"] -= 2;
                    tuong = Math.Min(TuongToiDa, tuong + SuaMoiAp);
                }
                else if (phan[0] == "nghi")
                {
                    ap--;
                    mau = Math.Min(MauToiDa, mau + NghiMoiAp);
                }
                else if (phan[0] == "an" && kho["do an"] > 0)
                {
                    kho["do an"]--;
                    mau = Math.Min(MauToiDa, mau + 10);
                }
                else if (phan[0] == "xong")
                {
                    break;
                }
                else
                {
                    Console.WriteLine($"Khong lam duoc. Cac noi: {string.Join(", ", apDiaDiem.Keys)}");
                }
            }
        }

        Console.WriteLine();
        Console.WriteLine("=== NHAT KY ===");
        Console.Write(nhatKy);
        Console.WriteLine($"Tong ha: {string.Join(" + ", daHa)} = {tongHa} con.");
    }
}

static string LamSachTen(string nhap)
{
    string ten = "";
    foreach (char c in nhap.Trim())
    {
        if (char.IsLetter(c) || c == ' ')
        {
            ten += c;
        }
    }
    if (ten == "")
    {
        return "Nguoi la";
    }
    return char.ToUpper(ten[0]) + ten.Substring(1).ToLower();
}

static string GiaiMa(string ma)
{
    var banTin = new StringBuilder();
    foreach (char c in ma)
    {
        banTin.Append(char.IsLetter(c) ? (char)(c - 1) : c);
    }
    return banTin.ToString();
}

static string ThanhMau(int giaTri, int toiDa)
{
    var thanh = new StringBuilder();
    for (int o = 1; o <= 10; o++)
    {
        thanh.Append(giaTri * 10 >= o * toiDa ? '#' : '.');
    }
    return $"[{thanh}] {giaTri}";
}

static void VeSan(List<int> hangZ, List<int> cachZ, List<int> loaiZ, bool conTuong)
{
    char[] kyHieu = { 'W', 'R' };
    char[,] san = new char[3, 16];
    for (int hang = 0; hang < 3; hang++)
    {
        for (int cot = 0; cot < 16; cot++)
        {
            san[hang, cot] = '.';
        }
    }
    for (int i = 0; i < hangZ.Count; i++)
    {
        san[hangZ[i], cachZ[i]] = kyHieu[loaiZ[i]];
    }
    for (int hang = 0; hang < 3; hang++)
    {
        var dong = new StringBuilder();
        dong.Append(conTuong ? '#' : ' ');
        for (int cot = 0; cot < 16; cot++)
        {
            dong.Append(san[hang, cot]);
        }
        Console.WriteLine(dong.ToString());
    }
}

static string DocLenh(string dong, out int mucTieu)
{
    string[] phan = dong.Trim().ToLower().Split(' ');
    mucTieu = 0;
    if (phan.Length > 1)
    {
        int.TryParse(phan[1], out mucTieu);
    }
    return phan[0];
}

static int TimGanNhat(List<int> cachZ)
{
    int gan = -1;
    for (int i = 0; i < cachZ.Count; i++)
    {
        if (gan == -1 || cachZ[i] < cachZ[gan])
        {
            gan = i;
        }
    }
    return gan;
}

static void BayTien(List<int> cachZ, List<int> loaiZ, ref int mau, ref int tuong)
{
    int[] tocLoai = { 3, 6 };
    int[] dapLoai = { 5, 3 };
    int[] canLoai = { 10, 6 };
    int soDap = 0;
    int soCan = 0;
    for (int i = 0; i < cachZ.Count; i++)
    {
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

static void DemNguoc(int n)
{
    if (n == 0)
    {
        Console.WriteLine("Chung toi roi!");
        return;
    }
    Console.Write($"{n}... ");
    DemNguoc(n - 1);
}

static void XemKho(Dictionary<string, int> kho)
{
    var dong = new List<string>();
    foreach (var mon in kho)
    {
        dong.Add($"{mon.Key} {mon.Value}");
    }
    Console.WriteLine($"Kho: {string.Join(", ", dong)}");
}

static void LucDo(string noi, Dictionary<string, int> kho, Random xucXac)
{
    var nhat = new Dictionary<string, int>();
    switch (noi)
    {
        case "sieuthi":
            nhat["do an"] = xucXac.Next(2, 5);
            nhat["dan"] = xucXac.Next(3, 7);
            break;
        case "nhatho":
            nhat["go"] = xucXac.Next(3, 6);
            nhat["bang gac"] = 1;
            break;
        case "dungcu":
            nhat["go"] = xucXac.Next(6, 11);
            break;
        case "sung":
            nhat["dan"] = xucXac.Next(18, 27);
            break;
        case "canhsat":
            nhat["dan"] = xucXac.Next(22, 33);
            nhat["bang gac"] = 1;
            break;
    }
    foreach (var mon in nhat)
    {
        kho[mon.Key] += mon.Value;
        Console.WriteLine($"+{mon.Value} {mon.Key}");
    }
}
