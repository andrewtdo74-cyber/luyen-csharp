using System.Text;

const int ApMoiNgay = 12;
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

int[] soWalker = { 4, 5, 6, 8, 9 };
int[] soRunner = { 0, 2, 4, 5, 6 };
var apDiaDiem = new Dictionary<string, int>
{
    ["sieuthi"] = 2,
    ["nhatho"] = 2,
    ["dungcu"] = 3,
    ["sung"] = 4,
    ["canhsat"] = 5
};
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
        var nguoi = new NguoiChoi(ten);
        var canCu = new CanCu();
        int[] daHa = new int[soWalker.Length];
        int tongHa = 0;
        var nhatKy = new StringBuilder();
        for (int dem = 1; dem <= soWalker.Length; dem++)
        {
            Console.WriteLine();
            Console.WriteLine($"--- DEM {dem}/{soWalker.Length} ---");
            int so = soWalker[dem - 1] + soRunner[dem - 1];
            Console.WriteLine($"{soWalker[dem - 1]} Walker, {soRunner[dem - 1]} Runner dang toi.");
            var bay = new List<Zombie>();
            var hangCho = new Queue<int>();
            for (int i = 0; i < soWalker[dem - 1]; i++)
            {
                hangCho.Enqueue(0);
                if (i < soRunner[dem - 1])
                {
                    hangCho.Enqueue(1);
                }
            }

            nguoi.NapTatCa();
            DemNguoc(3);
            int stt = 0;
            while ((bay.Count > 0 || hangCho.Count > 0) && nguoi.Mau > 0)
            {
                int soMoi = stt == 0 ? 3 : 2;
                while (soMoi > 0 && hangCho.Count > 0)
                {
                    int loai = hangCho.Dequeue();
                    if (loai == 0)
                    {
                        bay.Add(new Zombie("Walker", 60, 3, 5, 10, 12 + soMoi, stt % 3));
                    }
                    else
                    {
                        bay.Add(new Zombie("Runner", 35, 6, 3, 6, 12 + soMoi, stt % 3));
                    }
                    stt++;
                    soMoi--;
                }

                Console.WriteLine();
                VeSan(bay, canCu.Tuong > 0);
                for (int i = 0; i < bay.Count; i++)
                {
                    Console.Write($"{i + 1}.{bay[i].Ten}({bay[i].Mau}) ");
                }
                Console.WriteLine($"| sap toi: {hangCho.Count}");
                Console.WriteLine($"Mau   {ThanhMau(nguoi.Mau, NguoiChoi.MauToiDa)}");
                Console.WriteLine($"Tuong {ThanhMau(canCu.Tuong, CanCu.TuongToiDa)}");
                Console.WriteLine($"{nguoi.SungCam.Ten} {nguoi.SungCam.TrongBang}/{nguoi.SungCam.BangToiDa}");
                XemKho(nguoi.Kho);
                Console.Write("ban / dau / dao [so], doi, nap, bang: ");
                string lenh = DocLenh(Console.ReadLine(), out int mucTieu);
                if (lenh == "doi")
                {
                    nguoi.DoiSung();
                    Console.WriteLine($"Doi sang {nguoi.SungCam.Ten}.");
                    lenh = "ban";
                }
                Sung sung = nguoi.SungCam;
                int soDon = 0;
                int satThuong = sung.SatThuong;
                if (lenh == "ban")
                {
                    soDon = sung.PhatMoiLuot;
                }
                else if (lenh == "dau")
                {
                    soDon = 1;
                    satThuong = sung.SatThuong * 3;
                }
                else if (lenh == "dao")
                {
                    soDon = 1;
                    satThuong = 20;
                }
                else if (lenh == "nap")
                {
                    nguoi.Kho[sung.LoaiDan] -= sung.Nap(nguoi.Kho[sung.LoaiDan]);
                    Console.WriteLine($"Nap xong: {sung.TrongBang}/{sung.BangToiDa}.");
                }
                else if (lenh == "bang" && nguoi.Kho["bang gac"] > 0)
                {
                    nguoi.Kho["bang gac"]--;
                    nguoi.Hoi(25);
                    Console.WriteLine($"Bang bo xong, mau {nguoi.Mau}.");
                }
                else
                {
                    Console.WriteLine("Ban luong cuong, mat mot luot.");
                }

                for (int don = 1; don <= soDon; don++)
                {
                    if (bay.Count == 0)
                    {
                        break;
                    }
                    Zombie dich = TimGanNhat(bay);
                    if (mucTieu >= 1 && mucTieu <= bay.Count)
                    {
                        dich = bay[mucTieu - 1];
                    }
                    int tiLe = lenh == "dau" ? 40 : sung.TiLeTrung(dich.Cach);
                    if (lenh == "dao")
                    {
                        if (dich.Cach > 0)
                        {
                            Console.WriteLine("Chua con nao trong tam dao.");
                            break;
                        }
                        tiLe = 100;
                    }
                    else if (!sung.BopCo())
                    {
                        Console.WriteLine("Cach! Bang rong, go nap.");
                        break;
                    }
                    if (xucXac.Next(1, 101) > tiLe)
                    {
                        Console.WriteLine("Truot.");
                        continue;
                    }
                    dich.TrungDon(satThuong);
                    if (dich.ConSong)
                    {
                        Console.WriteLine($"Trung {dich.Ten}, con {dich.Mau} mau.");
                    }
                    else
                    {
                        bay.Remove(dich);
                        Console.WriteLine($"{dich.Ten} guc!");
                        mucTieu = 0;
                    }
                }

                BayTien(bay, nguoi, canCu);
            }

            daHa[dem - 1] = so - bay.Count - hangCho.Count;
            tongHa += daHa[dem - 1];
            nhatKy.AppendLine($"Dem {dem}: ha {daHa[dem - 1]}/{so} con, mau {nguoi.Mau}, tuong {canCu.Tuong}, dan {nguoi.Kho["dan"]}.");
            Console.WriteLine();
            if (nguoi.Mau == 0)
            {
                Console.WriteLine($"{ten} guc nga trong dem {dem}. THUA CUOC.");
                break;
            }
            Console.WriteLine($"{ten} song sot qua dem {dem}!");
            nguoi.Kho["dan"] += DanThuong;
            Console.WriteLine($"Nhat duoc {DanThuong} vien dan, dan: {nguoi.Kho["dan"]}.");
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
                Console.WriteLine($"AP {ap} | Mau {nguoi.Mau} | Tuong {canCu.Tuong}");
                XemKho(nguoi.Kho);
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
                    LucDo(phan[1], nguoi, xucXac);
                }
                else if (phan[0] == "sua" && nguoi.Kho["go"] >= 2)
                {
                    ap--;
                    nguoi.Kho["go"] -= 2;
                    canCu.Sua(50);
                }
                else if (phan[0] == "nghi")
                {
                    ap--;
                    nguoi.Hoi(10);
                }
                else if (phan[0] == "an" && nguoi.Kho["do an"] > 0)
                {
                    nguoi.Kho["do an"]--;
                    nguoi.Hoi(10);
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

static void VeSan(List<Zombie> bay, bool conTuong)
{
    char[,] san = new char[3, 16];
    for (int hang = 0; hang < 3; hang++)
    {
        for (int cot = 0; cot < 16; cot++)
        {
            san[hang, cot] = '.';
        }
    }
    foreach (var z in bay)
    {
        san[z.Hang, z.Cach] = z.Ten[0];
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

static Zombie TimGanNhat(List<Zombie> bay)
{
    Zombie gan = bay[0];
    foreach (var z in bay)
    {
        if (z.Cach < gan.Cach)
        {
            gan = z;
        }
    }
    return gan;
}

static void BayTien(List<Zombie> bay, NguoiChoi nguoi, CanCu canCu)
{
    int soDap = 0;
    int soCan = 0;
    foreach (var z in bay)
    {
        if (z.Cach > 0)
        {
            z.Buoc();
        }
        else if (canCu.Tuong > 0)
        {
            canCu.BiDap(z.DapTuong);
            soDap++;
        }
        else if (soCan < 3)
        {
            nguoi.BiCan(z.CanNguoi);
            soCan++;
        }
    }
    if (soDap > 0)
    {
        Console.WriteLine($"Ram! {soDap} con dap tuong, tuong con {canCu.Tuong}.");
    }
    if (soCan > 0)
    {
        Console.WriteLine($"{soCan} con cao ban, mau con {nguoi.Mau}.");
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

static void LucDo(string noi, NguoiChoi nguoi, Random xucXac)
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
            nhat["shell"] = xucXac.Next(3, 6);
            if (nguoi.TuiSung.Count == 1)
            {
                nguoi.TuiSung.Add(new Sung("Shotgun", "shell", 60, 1, 6, 90, 45));
                Console.WriteLine("Tim thay Shotgun!");
            }
            break;
        case "canhsat":
            nhat["dan"] = xucXac.Next(22, 33);
            nhat["shell"] = xucXac.Next(4, 8);
            nhat["bang gac"] = 1;
            break;
    }
    foreach (var mon in nhat)
    {
        nguoi.Kho[mon.Key] += mon.Value;
        Console.WriteLine($"+{mon.Value} {mon.Key}");
    }
}

class Zombie
{
    public string Ten { get; }
    public int Mau { get; private set; }
    public int Cach { get; private set; }
    public int Hang { get; }
    public int DapTuong { get; }
    public int CanNguoi { get; }
    private int toc;

    public Zombie(string ten, int mau, int toc, int dapTuong, int canNguoi, int cach, int hang)
    {
        Ten = ten;
        Mau = mau;
        this.toc = toc;
        DapTuong = dapTuong;
        CanNguoi = canNguoi;
        Cach = cach;
        Hang = hang;
    }

    public bool ConSong => Mau > 0;

    public void TrungDon(int satThuong)
    {
        Mau = Math.Max(0, Mau - satThuong);
    }

    public void Buoc()
    {
        Cach = Math.Max(0, Cach - toc);
    }
}

class NguoiChoi
{
    public const int MauToiDa = 100;
    public string Ten { get; }
    public int Mau { get; private set; } = MauToiDa;
    public Dictionary<string, int> Kho { get; } = new Dictionary<string, int>
    {
        ["dan"] = 24,
        ["shell"] = 0,
        ["bang gac"] = 2,
        ["go"] = 4,
        ["do an"] = 0
    };

    public List<Sung> TuiSung { get; } = new List<Sung>();
    public Sung SungCam { get; private set; }

    public NguoiChoi(string ten)
    {
        Ten = ten;
        SungCam = new Sung("Pistol", "dan", 20, 3, 12, 80, 80);
        TuiSung.Add(SungCam);
    }

    public void DoiSung()
    {
        int viTri = TuiSung.IndexOf(SungCam);
        SungCam = TuiSung[(viTri + 1) % TuiSung.Count];
    }

    public void NapTatCa()
    {
        foreach (var sung in TuiSung)
        {
            Kho[sung.LoaiDan] -= sung.Nap(Kho[sung.LoaiDan]);
        }
    }

    public void BiCan(int satThuong)
    {
        Mau = Math.Max(0, Mau - satThuong);
    }

    public void Hoi(int luong)
    {
        Mau = Math.Min(MauToiDa, Mau + luong);
    }
}

class CanCu
{
    public const int TuongToiDa = 200;
    public int Tuong { get; private set; } = TuongToiDa;

    public void BiDap(int satThuong)
    {
        Tuong = Math.Max(0, Tuong - satThuong);
    }

    public void Sua(int luong)
    {
        Tuong = Math.Min(TuongToiDa, Tuong + luong);
    }
}

class Sung
{
    public string Ten { get; }
    public string LoaiDan { get; }
    public int SatThuong { get; }
    public int PhatMoiLuot { get; }
    public int BangToiDa { get; }
    public int TrongBang { get; private set; }
    private int tiLeGan;
    private int tiLeXa;

    public Sung(string ten, string loaiDan, int satThuong, int phatMoiLuot, int bangToiDa, int tiLeGan, int tiLeXa)
    {
        Ten = ten;
        LoaiDan = loaiDan;
        SatThuong = satThuong;
        PhatMoiLuot = phatMoiLuot;
        BangToiDa = bangToiDa;
        TrongBang = bangToiDa;
        this.tiLeGan = tiLeGan;
        this.tiLeXa = tiLeXa;
    }

    public int TiLeTrung(int cach) => cach <= 6 ? tiLeGan : tiLeXa;

    public bool BopCo()
    {
        if (TrongBang == 0)
        {
            return false;
        }
        TrongBang--;
        return true;
    }

    public int Nap(int dangCo)
    {
        int lay = Math.Min(BangToiDa - TrongBang, dangCo);
        TrongBang += lay;
        return lay;
    }
}
