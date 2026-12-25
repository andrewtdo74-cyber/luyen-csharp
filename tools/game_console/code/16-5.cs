using System.Text;
using System.Text.Json;

const int ApMoiNgay = 12;
const int DanThuong = 12;
const int NhipChu = 20;
const int NhipDem = 400;
const int GiayKeoRao = 150;
const int GiayMoiLuot = 10;
const string FileNhatKy = "nhat-ky.txt";
const string FileLuu = "save.json";
const string FileDiem = "diem.json";

Console.WriteLine("====================================");
Console.WriteLine("        ZOMBIE TOWN SURVIVAL");
Console.WriteLine("====================================");
Console.WriteLine();
Console.WriteLine("  (x_x)     (x_x)     (x_x)");
Console.WriteLine("  /|_|\\     /|_|\\     /|_|\\");
Console.WriteLine("   / \\       / \\       / \\");
Console.WriteLine();
Console.Write("Radio: ");
await GoChuAsync("\"Khoa cua lai. Chung dang toi!\"");
Console.WriteLine();
Console.Write("Ten nguoi song sot: ");
string ten = LamSachTen(Console.ReadLine() ?? "");
Console.WriteLine($"Chao {ten}, dem nay se dai day.");

Random xucXac = new Random(7);
var menu = new Dictionary<string, Func<Task>>
{
    ["choi"] = () => ChoiMoiAsync(ten, xucXac),
    ["tiep"] = () => ChoiTiepAsync(xucXac),
    ["huongdan"] = HuongDanAsync,
    ["nhatky"] = () =>
    {
        XemNhatKy();
        return Task.CompletedTask;
    },
    ["xephang"] = () =>
    {
        XepHang();
        return Task.CompletedTask;
    },
    ["thoat"] = () => GoChuAsync("Hen gap lai.")
};
string chon = "";
while (chon != "thoat")
{
    Console.WriteLine();
    Console.WriteLine($"Menu: {string.Join(" / ", menu.Keys)}");
    Console.Write("Chon: ");
    chon = Nhap("thoat");
    if (menu.TryGetValue(chon, out var lam))
    {
        await lam();
    }
    else
    {
        Console.WriteLine("Khong co lua chon nay.");
    }
}

static async Task ChoiMoiAsync(string ten, Random xucXac)
{
    File.WriteAllText(FileNhatKy, $"Nguoi song sot: {ten}\n");
    Zombie.TongHa = 0;
    await ChoiGameAsync(new NguoiChoi(ten), new CanCu(), 1, xucXac);
}

static async Task HuongDanAsync()
{
    await GoChuAsync("Ban ngay co 12 AP: di luc do, sua tuong (2 go), gia co (6 go), nghi.");
    await GoChuAsync("Ban dem giu tuong va song sot toi sang.");
    await GoChuAsync($"Du pin, xang, radio thi no may tu dem {BangDem.SoDem}, giu nha {GiayKeoRao} giay.");
}

static async Task GoiVyAsync(string ten)
{
    Console.WriteLine();
    await GoChuAsync($"{ten}: Dai City, co ai nghe khong?");
    await Task.Delay(NhipDem * 5);
    await GoChuAsync("Vy: Co. Ai do? Ban o dau?");
    await GoChuAsync($"{ten}: {ten} day. Dem nao toi cung nghe dai.");
    await GoChuAsync("Vy: Toi tuong toi noi mot minh.");
    await GoChuAsync($"{ten}: Xe du xang roi. Toi toi City.");
    await GoChuAsync("Vy: Duoi chan dai dong lam. Toi gan thi dung bam coi.");
}

static async Task GoChuAsync(string chu)
{
    foreach (char c in chu)
    {
        Console.Write(c);
        await Task.Delay(NhipChu);
    }
    Console.WriteLine();
}

static async Task ChoiGameAsync(NguoiChoi nguoi, CanCu canCu, int tuDem, Random xucXac)
{
    canCu.TuongSap += () => Console.WriteLine("!!! TUONG SAP !!! Chung vao toi noi roi.");
    canCu.TuongSap += () => File.AppendAllText(FileNhatKy, "Tuong sap!\n");
    nguoi.NhiemVu.CoTin += tin => Console.WriteLine($"*** NHIEM VU: {tin} ***");
    nguoi.MauYeu += mau => Console.WriteLine($"!!! Chi con {mau} mau. Xem Tui, go: dung <so>.");

    for (int dem = tuDem; ; dem++)
    {
        DotZombie dot = BangDem.DanhSach[Math.Min(dem, BangDem.SoDem) - 1];
        if (dem > 1)
        {
            nguoi.ThaoDan();
            LuuGame(nguoi, canCu, dem);
            Console.WriteLine();
            Console.WriteLine($"--- SANG NGAY {dem} --- (da luu game)");
            Console.WriteLine($"Radio nhan ma: {dot.Radio}");
            string tin = GiaiMa(dot.Radio);
            if (!nguoi.NhiemVu.CoPin)
            {
                tin = tin.Substring(0, tin.Length / 2) + "... (het pin)";
            }
            Console.Write("Giai ma: ");
            await GoChuAsync(tin);

            bool daCoRadio = nguoi.NhiemVu.CoRadio;
            DiBanNgay(nguoi, canCu, xucXac);
            if (nguoi.NhiemVu.CoRadio && !daCoRadio)
            {
                await GoiVyAsync(nguoi.Ten);
            }
        }

        bool keoRao = false;
        if (dem >= BangDem.SoDem && nguoi.NhiemVu.CoRadio)
        {
            Console.Write("Do du ca roi. No may keo rao dem nay (co / khong)? ");
            keoRao = Nhap("khong") == "co";
        }

        int haTruoc = Zombie.TongHa;
        int mauTruoc = nguoi.Mau;
        int tuongTruoc = canCu.Tuong;
        Console.WriteLine();
        Console.WriteLine($"--- DEM {dem}/{Math.Max(dem, BangDem.SoDem)} ---");
        Console.WriteLine($"{dot.Walker} Walker, {dot.Runner} Runner, {dot.Tank} Tank dang toi.");
        await ChienDemAsync(dot, keoRao, nguoi, canCu, xucXac);
        var kq = new KetQuaDem(dem, Zombie.TongHa - haTruoc, mauTruoc - nguoi.Mau, tuongTruoc - canCu.Tuong);
        File.AppendAllText(FileNhatKy, $"{kq}\n");
        Console.WriteLine();
        Console.WriteLine($"Ket qua: ha {kq.Ha}, mat {kq.MatMau} mau, mat {kq.MatTuong} tuong. {DanhGia(kq)}");
        Console.WriteLine();
        if (nguoi.Mau == 0)
        {
            Console.WriteLine($"{nguoi.Ten} guc nga trong dem {dem}. THUA CUOC.");
            File.Delete(FileLuu);
            GhiDiem(nguoi.Ten, dem - 1);
            return;
        }
        if (keoRao)
        {
            await GoChuAsync("Rao da mo. Xe truon qua, thi tran tat dan sau lung.");
            await GoChuAsync("Vy: Ban toi dau roi?");
            await GoChuAsync($"{nguoi.Ten}: Vua ra khoi thi tran.");
            await GoChuAsync("Vy: Vay toi noi tiep nhe. Cho ban do buon ngu.");
            await GoChuAsync("BAN DA THOAT KHOI THI TRAN!");
            Console.WriteLine($"Tong ha {Zombie.TongHa} con.");
            File.Delete(FileLuu);
            GhiDiem(nguoi.Ten, dem, true);
            return;
        }
        Console.WriteLine($"{nguoi.Ten} song sot qua dem {dem}!");
        nguoi.Kho[VatLieu.Dan] += DanThuong;
        Console.WriteLine($"Nhat duoc {DanThuong} vien dan, dan: {nguoi.Kho[VatLieu.Dan]}.");
    }
}

static List<Diem> DocDiem()
{
    if (!File.Exists(FileDiem))
    {
        return new List<Diem>();
    }
    return JsonSerializer.Deserialize<List<Diem>>(File.ReadAllText(FileDiem)) ?? new List<Diem>();
}

static void GhiDiem(string ten, int soDem, bool thoatTown = false)
{
    var ds = DocDiem();
    ds.Add(new Diem(ten, soDem, Zombie.TongHa, thoatTown));
    File.WriteAllText(FileDiem, JsonSerializer.Serialize(ds));
    XepHang();
}

static void XepHang()
{
    var ds = DocDiem();
    if (!ds.Any())
    {
        Console.WriteLine("Chua co ai trong bang xep hang.");
        return;
    }
    Console.WriteLine("=== BANG XEP HANG ===");
    var top = ds.OrderByDescending(d => d.Tong).Take(5).ToList();
    for (int i = 0; i < top.Count; i++)
    {
        Console.WriteLine($"{i + 1}. {top[i].Ten,-10} {top[i].Tong,5} diem ({top[i].SoDem} dem, {top[i].Ha} con)");
    }
    Console.WriteLine($"Da choi {ds.Count} van, trung binh {ds.Average(d => d.SoDem):F1} dem.");
}

static async Task ChoiTiepAsync(Random xucXac)
{
    try
    {
        BanLuu? ban = JsonSerializer.Deserialize<BanLuu>(File.ReadAllText(FileLuu));
        if (ban == null || ban.Dem < 2)
        {
            throw new JsonException("Ban luu khong dung.");
        }
        Zombie.TongHa = ban.TongHa;
        Console.WriteLine($"Chao mung tro lai, {ban.Ten}. Ngay {ban.Dem}, mau {ban.Mau}, tuong {ban.Tuong}.");
        await ChoiGameAsync(new NguoiChoi(ban), new CanCu(ban.Tuong, ban.TuongToiDa), ban.Dem, xucXac);
    }
    catch (FileNotFoundException)
    {
        Console.WriteLine("Chua co game nao duoc luu.");
    }
    catch (JsonException)
    {
        Console.WriteLine("File luu bi hong. Hay choi game moi.");
    }
}

static void LuuGame(NguoiChoi nguoi, CanCu canCu, int dem)
{
    var ban = new BanLuu
    {
        Ten = nguoi.Ten,
        Dem = dem,
        Mau = nguoi.Mau,
        Tuong = canCu.Tuong,
        TuongToiDa = canCu.TuongToiDa,
        TongHa = Zombie.TongHa,
        CoShotgun = nguoi.TuiSung.Count > 1,
        Kho = nguoi.Kho,
        TuiDo = nguoi.TuiDo.Select(mon => mon.Ten).ToList(),
        CoPin = nguoi.NhiemVu.CoPin,
        SoXang = nguoi.NhiemVu.SoXang,
        CoRadio = nguoi.NhiemVu.CoRadio
    };
    var tuyChon = new JsonSerializerOptions { WriteIndented = true };
    File.WriteAllText(FileLuu, JsonSerializer.Serialize(ban, tuyChon));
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

static void XemNhatKy()
{
    if (!File.Exists(FileNhatKy))
    {
        Console.WriteLine("Chua co nhat ky nao.");
        return;
    }
    foreach (string dong in File.ReadAllLines(FileNhatKy))
    {
        Console.WriteLine($"| {dong}");
    }
}

static string Nhap(string macDinh) => Console.ReadLine()?.Trim().ToLower() ?? macDinh;

static T Boc<T>(List<T> ds, Random xucXac) => ds[xucXac.Next(ds.Count)];

static string DanhGia(KetQuaDem kq) => kq switch
{
    { MatMau: 0, MatTuong: 0 } => "Hoan hao!",
    { MatMau: 0 } => "Vung vang.",
    { MatMau: >= 60 } => "Suyt chet!",
    _ => "Tam on."
};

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
    string[] phan = dong.Split(' ');
    mucTieu = 0;
    if (phan.Length > 1)
    {
        int.TryParse(phan[1], out mucTieu);
    }
    return phan[0];
}

static void DonXac(List<Zombie> bay)
{
    foreach (var z in bay.Where(z => !z.ConSong))
    {
        Console.WriteLine($"{z.Ten} guc!");
        Zombie.TongHa++;
    }
    bay.RemoveAll(z => !z.ConSong);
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

static async Task DemNguocAsync(int n)
{
    if (n == 0)
    {
        Console.WriteLine("Chung toi roi!");
        return;
    }
    Console.Write($"{n}... ");
    await Task.Delay(NhipDem);
    await DemNguocAsync(n - 1);
}

static void XemKho(NguoiChoi nguoi)
{
    var tui = nguoi.TuiDo.Select((mon, i) => $"{i + 1}.{mon.Ten}");
    var kho = nguoi.Kho.Select(mon => $"{mon.Key} {mon.Value}");
    Console.WriteLine($"Tui: {string.Join(" ", tui)}");
    Console.WriteLine($"Kho: {string.Join(", ", kho)}");
}

static void LucDo(DiaDiem noi, NguoiChoi nguoi, int heSo, Random xucXac)
{
    var nhat = new Dictionary<VatLieu, int>();
    switch (noi)
    {
        case DiaDiem.SieuThi:
            nhat[VatLieu.DoAn] = xucXac.Next(2, 5);
            nhat[VatLieu.Dan] = xucXac.Next(3, 7);
            break;
        case DiaDiem.NhaTho:
            nhat[VatLieu.Go] = xucXac.Next(3, 6);
            nguoi.NhatDo(Boc(new List<IVatPham> { new BangGac(), new Medkit(), new BomXang() }, xucXac));
            break;
        case DiaDiem.DungCu:
            nhat[VatLieu.Go] = xucXac.Next(6, 11);
            break;
        case DiaDiem.BenhVien:
            nguoi.NhatDo(new Medkit());
            nguoi.NhatDo(new BangGac());
            break;
        case DiaDiem.TiemSung:
            nhat[VatLieu.Dan] = xucXac.Next(18, 27);
            nhat[VatLieu.Shell] = xucXac.Next(3, 6);
            if (nguoi.TuiSung.Count == 1)
            {
                nguoi.NhatShotgun();
                nhat[VatLieu.Shell] += 6;
                Console.WriteLine("Tim thay Shotgun!");
            }
            break;
        case DiaDiem.CanhSat:
            nhat[VatLieu.Dan] = xucXac.Next(22, 33);
            nhat[VatLieu.Shell] = xucXac.Next(4, 8);
            nguoi.NhatDo(new BomXang());
            break;
        case DiaDiem.TramXang:
            nhat[VatLieu.Go] = xucXac.Next(1, 4);
            nguoi.NhatDo(new BomXang());
            break;
    }
    foreach (var mon in nhat)
    {
        nguoi.Kho[mon.Key] += mon.Value * heSo;
        Console.WriteLine($"+{mon.Value * heSo} {mon.Key}");
    }
}

static async Task ChienDemAsync(DotZombie dot, bool keoRao, NguoiChoi nguoi, CanCu canCu, Random xucXac)
{
    var bay = new List<Zombie>();
    var hangCho = new Queue<Zombie>();
    for (int i = 0; i < dot.Tank; i++)
    {
        hangCho.Enqueue(new Tank());
    }
    for (int i = 0; i < dot.Walker; i++)
    {
        hangCho.Enqueue(new Walker());
        if (i < dot.Runner)
        {
            hangCho.Enqueue(new Runner());
        }
    }

    nguoi.NapTatCa();
    await DemNguocAsync(3);
    if (keoRao)
    {
        await GoChuAsync("May de ba lan moi no. Day toi cang ra.");
    }
    int stt = 0;
    int giay = 0;
    while ((bay.Count > 0 || hangCho.Count > 0) && nguoi.Mau > 0 && !(keoRao && giay >= GiayKeoRao))
    {
        int soMoi = stt == 0 || keoRao ? 3 : 2;
        while (soMoi > 0 && hangCho.Count > 0)
        {
            Zombie moi = hangCho.Dequeue();
            moi.VaoSan(12 + soMoi, stt % 3);
            bay.Add(moi);
            Console.WriteLine($"{moi.Ten}: {moi.TiengKeu}");
            stt++;
            soMoi--;
        }

        Console.WriteLine();
        VeSan(bay, canCu.Tuong > 0);
        for (int i = 0; i < bay.Count; i++)
        {
            Console.Write($"{i + 1}.{bay[i].Ten}({bay[i].Mau}) ");
        }
        Console.WriteLine();
        var theoLoai = bay.GroupBy(z => z.Ten).Select(g => $"{g.Key} x{g.Count()}");
        Console.WriteLine($"Tren san: {string.Join(", ", theoLoai)} | sap toi: {hangCho.Count}, tong {bay.Sum(z => z.Mau)} mau");
        Console.WriteLine($"Mau   {ThanhMau(nguoi.Mau, NguoiChoi.MauToiDa)}");
        Console.WriteLine($"Tuong {ThanhMau(canCu.Tuong, canCu.TuongToiDa)}");
        if (keoRao)
        {
            Console.WriteLine($"Rao   {ThanhMau(giay, GiayKeoRao)}/{GiayKeoRao} giay");
        }
        Console.WriteLine($"{nguoi.SungCam.Ten} {nguoi.SungCam.TrongBang}/{nguoi.SungCam.BangToiDa}");
        XemKho(nguoi);
        Console.WriteLine("ban / dau / dao [so], doi, nap, dung <so>, ngam: gan / yeu / khoe");
        Console.Write("> ");
        string lenh = DocLenh(Nhap("nap"), out int mucTieu);
        TanCong(lenh, mucTieu, nguoi, bay, xucXac);
        DonXac(bay);
        BayTien(bay, nguoi, canCu);
        giay += GiayMoiLuot;
        if (keoRao && giay == 60)
        {
            await GoChuAsync("Vy: Toi nghe duoc ca tieng may.");
        }
    }
}

static void TanCong(string lenh, int mucTieu, NguoiChoi nguoi, List<Zombie> bay, Random xucXac)
{
    var cachNgam = new Dictionary<string, Func<List<Zombie>, Zombie>>
    {
        ["gan"] = ds => ds.OrderBy(z => z.Cach).First(),
        ["yeu"] = ds => ds.OrderBy(z => z.Mau).ThenBy(z => z.Cach).First(),
        ["khoe"] = ds => ds.OrderByDescending(z => z.DapTuong).ThenBy(z => z.Cach).First()
    };
    if (cachNgam.ContainsKey(lenh))
    {
        nguoi.CachNgam = cachNgam[lenh];
        Console.WriteLine($"Tu gio ngam con {lenh} nhat.");
        lenh = "ban";
    }
    if (lenh == "doi")
    {
        nguoi.DoiSung();
        Console.WriteLine($"Doi sang {nguoi.SungCam.Ten}.");
        lenh = "ban";
    }
    VuKhi vuKhi = lenh == "dao" ? nguoi.Dao : nguoi.SungCam;
    int soDon = 0;
    int satThuong = vuKhi.SatThuong;
    if (lenh == "ban" || lenh == "dao")
    {
        soDon = vuKhi.PhatMoiLuot;
    }
    else if (lenh == "dau")
    {
        soDon = 1;
        satThuong = vuKhi.SatThuong * 3;
    }
    else if (lenh == "nap")
    {
        Sung sung = nguoi.SungCam;
        nguoi.Kho[sung.LoaiDan] -= sung.Nap(nguoi.Kho[sung.LoaiDan]);
        Console.WriteLine($"Nap xong: {sung.TrongBang}/{sung.BangToiDa}.");
    }
    else if (lenh == "dung" && mucTieu >= 1 && mucTieu <= nguoi.TuiDo.Count)
    {
        IVatPham mon = nguoi.TuiDo[mucTieu - 1];
        nguoi.TuiDo.Remove(mon);
        Console.WriteLine($"Dung {mon.Ten}.");
        mon.Dung(nguoi, bay);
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
        Zombie dich = nguoi.CachNgam(bay);
        if (mucTieu >= 1 && mucTieu <= bay.Count)
        {
            dich = bay[mucTieu - 1];
        }
        try
        {
            vuKhi.RaDon(dich.Cach);
        }
        catch (KhongDanhDuocException ex)
        {
            Console.WriteLine(ex.Message);
            break;
        }
        int tiLe = lenh == "dau" ? 40 : vuKhi.TiLeTrung(dich.Cach);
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
            DonXac(bay);
            mucTieu = 0;
        }
    }
}

static void DiBanNgay(NguoiChoi nguoi, CanCu canCu, Random xucXac)
{
    var daLuc = new HashSet<DiaDiem>();
    int ap = ApMoiNgay;
    DiaDiem noiTrung = Boc(BangDem.ApDiaDiem.Keys.ToList(), xucXac);
    Console.WriteLine($"Tin don: hom nay {noiTrung} con nhieu do, luc duoc gap doi.");
    while (ap > 0)
    {
        Console.WriteLine();
        Console.WriteLine($"AP {ap} | Mau {nguoi.Mau} | Tuong {canCu.Tuong}/{canCu.TuongToiDa} | {nguoi.NhiemVu.MucTieu}");
        XemKho(nguoi);
        Console.Write("di <noi> / sua / giaco / nghi / an / xong: ");
        string[] phan = Nhap("xong").Split(' ');
        if (phan[0] == "di" && phan.Length > 1
            && Enum.TryParse(phan[1], true, out DiaDiem noi)
            && BangDem.ApDiaDiem.TryGetValue(noi, out int gia))
        {
            if (gia > ap)
            {
                Console.WriteLine($"Can {gia} AP, khong du.");
                continue;
            }
            if (!daLuc.Add(noi))
            {
                Console.WriteLine("Hom nay luc noi nay roi.");
                continue;
            }
            ap -= gia;
            LucDo(noi, nguoi, noi == noiTrung ? 2 : 1, xucXac);
            nguoi.NhiemVu.DenNoi(noi);
        }
        else if (phan[0] == "sua" && nguoi.Kho[VatLieu.Go] >= 2)
        {
            ap--;
            nguoi.Kho[VatLieu.Go] -= 2;
            canCu.Sua(50);
        }
        else if (phan[0] == "giaco" && ap >= 2 && nguoi.Kho[VatLieu.Go] >= 6)
        {
            ap -= 2;
            nguoi.Kho[VatLieu.Go] -= 6;
            canCu.GiaCo();
        }
        else if (phan[0] == "nghi")
        {
            ap--;
            nguoi.Hoi(10);
        }
        else if (phan[0] == "an" && nguoi.Kho[VatLieu.DoAn] > 0)
        {
            nguoi.Kho[VatLieu.DoAn]--;
            nguoi.Hoi(10);
        }
        else if (phan[0] == "xong")
        {
            break;
        }
        else
        {
            Console.WriteLine($"Khong lam duoc. Cac noi: {string.Join(", ", BangDem.ApDiaDiem.Keys)}");
        }
    }
}

abstract class Zombie
{
    public static int TongHa { get; set; }
    public string Ten { get; }
    public int Mau { get; private set; }
    public int Cach { get; private set; }
    public int Hang { get; private set; }
    public int DapTuong { get; }
    public int CanNguoi { get; }
    private int toc;

    public Zombie(string ten, int mau, int toc, int dapTuong, int canNguoi)
    {
        Ten = ten;
        Mau = mau;
        this.toc = toc;
        DapTuong = dapTuong;
        CanNguoi = canNguoi;
    }

    public abstract string TiengKeu { get; }
    public bool ConSong => Mau > 0;

    public void VaoSan(int cach, int hang)
    {
        Cach = cach;
        Hang = hang;
    }

    public virtual void TrungDon(int satThuong)
    {
        Mau = Math.Max(0, Mau - satThuong);
    }

    public virtual void Buoc()
    {
        Cach = Math.Max(0, Cach - toc);
    }
}

class Walker : Zombie
{
    public Walker() : base("Walker", 60, 3, 5, 10) { }
    public override string TiengKeu => "Grrr...";
}

class Runner : Zombie
{
    public Runner() : base("Runner", 35, 6, 3, 6) { }
    public override string TiengKeu => "Kheeec!";
}

class Tank : Zombie
{
    private bool dangNghi;

    public Tank() : base("Tank", 160, 4, 20, 30) { }
    public override string TiengKeu => "RAAAH! Mat dat rung len.";

    public override void TrungDon(int satThuong)
    {
        base.TrungDon(satThuong - 5);
    }

    public override void Buoc()
    {
        if (!dangNghi)
        {
            base.Buoc();
        }
        dangNghi = !dangNghi;
    }
}

class NguoiChoi
{
    public const int MauToiDa = 100;
    private const int MucYeu = 40;
    public event Action<int>? MauYeu;
    public string Ten { get; }
    public int Mau { get; private set; } = MauToiDa;
    public Dictionary<VatLieu, int> Kho { get; } = new Dictionary<VatLieu, int>
    {
        [VatLieu.Dan] = 36,
        [VatLieu.Shell] = 0,
        [VatLieu.Go] = 4,
        [VatLieu.DoAn] = 0
    };

    public List<IVatPham> TuiDo { get; } = new List<IVatPham> { new BangGac(), new BangGac() };
    public List<Sung> TuiSung { get; } = new List<Sung>();
    public Sung SungCam { get; private set; }
    public Dao Dao { get; } = new Dao();
    public NhiemVu NhiemVu { get; } = new NhiemVu();
    public Func<List<Zombie>, Zombie> CachNgam { get; set; } = ds => ds.OrderBy(z => z.Cach).First();

    public NguoiChoi(string ten)
    {
        Ten = ten;
        SungCam = new Sung("Pistol", VatLieu.Dan, 20, 3, 12, 80, 80);
        TuiSung.Add(SungCam);
    }

    public void NhatDo(IVatPham mon)
    {
        TuiDo.Add(mon);
        Console.WriteLine($"Nhat duoc {mon.Ten}: {mon.MoTa}");
    }

    public void DoiSung()
    {
        int viTri = TuiSung.IndexOf(SungCam);
        SungCam = TuiSung[(viTri + 1) % TuiSung.Count];
    }

    public NguoiChoi(BanLuu ban) : this(ban.Ten)
    {
        Mau = ban.Mau;
        Kho = ban.Kho;
        NhiemVu = new NhiemVu(ban.CoPin, ban.SoXang, ban.CoRadio);
        TuiDo.Clear();
        foreach (string tenMon in ban.TuiDo)
        {
            TuiDo.Add(TaoDo(tenMon));
        }
        if (ban.CoShotgun)
        {
            NhatShotgun();
        }
    }

    private static IVatPham TaoDo(string tenMon) => tenMon switch
    {
        "Medkit" => new Medkit(),
        "Bom xang" => new BomXang(),
        _ => new BangGac()
    };

    public void NhatShotgun()
    {
        TuiSung.Add(new Sung("Shotgun", VatLieu.Shell, 60, 1, 6, 90, 45));
    }

    public void ThaoDan()
    {
        foreach (var sung in TuiSung)
        {
            Kho[sung.LoaiDan] += sung.Thao();
        }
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
        int mauCu = Mau;
        Mau = Math.Max(0, Mau - satThuong);
        if (mauCu > MucYeu && Mau <= MucYeu && Mau > 0)
        {
            MauYeu?.Invoke(Mau);
        }
    }

    public void Hoi(int luong)
    {
        Mau = Math.Min(MauToiDa, Mau + luong);
    }
}

class CanCu
{
    public int TuongToiDa { get; private set; } = 200;
    public event Action? TuongSap;
    public int Tuong { get; private set; } = 200;

    public CanCu() { }

    public CanCu(int tuong, int toiDa)
    {
        TuongToiDa = Math.Max(200, toiDa);
        Tuong = Math.Min(TuongToiDa, tuong);
    }

    public void BiDap(int satThuong)
    {
        Tuong = Math.Max(0, Tuong - satThuong);
        if (Tuong == 0)
        {
            TuongSap?.Invoke();
        }
    }

    public void GiaCo()
    {
        TuongToiDa += 50;
        Sua(50);
    }

    public void Sua(int luong)
    {
        Tuong = Math.Min(TuongToiDa, Tuong + luong);
    }
}

abstract class VuKhi
{
    public string Ten { get; }
    public int SatThuong { get; }
    public int PhatMoiLuot { get; }

    public VuKhi(string ten, int satThuong, int phatMoiLuot)
    {
        Ten = ten;
        SatThuong = satThuong;
        PhatMoiLuot = phatMoiLuot;
    }

    public abstract int TiLeTrung(int cach);
    public abstract void RaDon(int cach);
}

class Dao : VuKhi
{
    public Dao() : base("Dao", 20, 2) { }
    public override int TiLeTrung(int cach) => 90;

    public override void RaDon(int cach)
    {
        if (cach > 0)
        {
            throw new KhongDanhDuocException("Chua con nao trong tam dao.");
        }
    }
}

class Sung : VuKhi
{
    public VatLieu LoaiDan { get; }
    public int BangToiDa { get; }
    public int TrongBang { get; private set; }
    private int tiLeGan;
    private int tiLeXa;

    public Sung(string ten, VatLieu loaiDan, int satThuong, int phatMoiLuot, int bangToiDa, int tiLeGan, int tiLeXa)
        : base(ten, satThuong, phatMoiLuot)
    {
        LoaiDan = loaiDan;
        BangToiDa = bangToiDa;
        this.tiLeGan = tiLeGan;
        this.tiLeXa = tiLeXa;
    }

    public override int TiLeTrung(int cach) => cach <= 6 ? tiLeGan : tiLeXa;

    public override void RaDon(int cach)
    {
        if (TrongBang == 0)
        {
            throw new KhongDanhDuocException("Cach! Bang rong, go nap.");
        }
        TrongBang--;
    }

    public int Thao()
    {
        int lay = TrongBang;
        TrongBang = 0;
        return lay;
    }

    public int Nap(int dangCo)
    {
        int lay = Math.Min(BangToiDa - TrongBang, dangCo);
        TrongBang += lay;
        return lay;
    }
}

class NhiemVu
{
    public const int XangCan = 3;
    public event Action<string>? CoTin;
    public bool CoPin { get; private set; }
    public int SoXang { get; private set; }
    public bool CoRadio { get; private set; }

    public NhiemVu() { }

    public NhiemVu(bool coPin, int soXang, bool coRadio)
    {
        CoPin = coPin;
        SoXang = soXang;
        CoRadio = coRadio;
    }

    public string MucTieu => this switch
    {
        { CoPin: false } => "Tim pin o SieuThi",
        { SoXang: < XangCan } => $"Gom xang o TramXang ({SoXang}/{XangCan})",
        { CoRadio: false } => "Tim radio o CanhSat",
        _ => $"No may tu dem {BangDem.SoDem}"
    };

    public void DenNoi(DiaDiem noi)
    {
        string mucTieuCu = MucTieu;
        if (noi == DiaDiem.SieuThi)
        {
            CoPin = true;
        }
        else if (noi == DiaDiem.TramXang && SoXang < XangCan)
        {
            SoXang++;
        }
        else if (noi == DiaDiem.CanhSat && CoPin && SoXang == XangCan)
        {
            CoRadio = true;
        }
        if (MucTieu != mucTieuCu)
        {
            CoTin?.Invoke(MucTieu);
        }
    }
}

interface IVatPham
{
    string Ten { get; }
    string MoTa { get; }
    void Dung(NguoiChoi nguoi, List<Zombie> bay);
}

class BangGac : IVatPham
{
    public string Ten => "Bang gac";
    public string MoTa => "hoi 25 mau";
    public void Dung(NguoiChoi nguoi, List<Zombie> bay) => nguoi.Hoi(25);
}

class Medkit : IVatPham
{
    public string Ten => "Medkit";
    public string MoTa => "hoi 60 mau";
    public void Dung(NguoiChoi nguoi, List<Zombie> bay) => nguoi.Hoi(60);
}

class BomXang : IVatPham
{
    public string Ten => "Bom xang";
    public string MoTa => "dot ca bay 40 sat thuong, Tank chi 20";
    public void Dung(NguoiChoi nguoi, List<Zombie> bay)
    {
        foreach (var z in bay)
        {
            z.TrungDon(z is Tank ? 20 : 40);
        }
    }
}

class KhongDanhDuocException : Exception
{
    public KhongDanhDuocException(string message) : base(message) { }
}

static class BangDem
{
    public static List<DotZombie> DanhSach { get; } = new List<DotZombie>
    {
        new DotZombie(4, 0, 0, ""),
        new DotZombie(5, 2, 0, "SVOOFS EBOH UPJ, HJV WJFO EBO"),
        new DotZombie(6, 2, 1, "DP NPU DPO SBU UP, EVOH DIP OP UPJ UVPOH"),
        new DotZombie(6, 3, 1, "EBOH USPO UIJ EVOH MFO UJFOH"),
        new DotZombie(7, 3, 1, "HPN HP NB HJB DP UVPOH EJ"),
        new DotZombie(7, 4, 1, "DIVOH UPJ WJ UJFOH EPOH, OIP EJFV EP"),
        new DotZombie(8, 4, 1, "USBN YBOH DPO OIJFV CPN YBOH"),
        new DotZombie(8, 5, 1, "WBO DPO OHVPJ EBOH OHIF EBJ"),
        new DotZombie(9, 5, 1, "EFN OBZ EPOH IPO NPJ EFN"),
        new DotZombie(10, 6, 2, "OP NBZ MB DB UIJ USBO LFP UPJ")
    };
    public static int SoDem => DanhSach.Count;
    public static Dictionary<DiaDiem, int> ApDiaDiem { get; } = new Dictionary<DiaDiem, int>
    {
        [DiaDiem.SieuThi] = 2,
        [DiaDiem.NhaTho] = 2,
        [DiaDiem.DungCu] = 3,
        [DiaDiem.TiemSung] = 4,
        [DiaDiem.CanhSat] = 5,
        [DiaDiem.BenhVien] = 4,
        [DiaDiem.TramXang] = 3
    };
}

class BanLuu
{
    public string Ten { get; set; } = "";
    public int Dem { get; set; }
    public int Mau { get; set; }
    public int Tuong { get; set; }
    public int TuongToiDa { get; set; }
    public int TongHa { get; set; }
    public bool CoShotgun { get; set; }
    public Dictionary<VatLieu, int> Kho { get; set; } = new Dictionary<VatLieu, int>();
    public List<string> TuiDo { get; set; } = new List<string>();
    public bool CoPin { get; set; }
    public int SoXang { get; set; }
    public bool CoRadio { get; set; }
}

record Diem(string Ten, int SoDem, int Ha, bool ThoatTown = false)
{
    public int Tong => SoDem * 100 + Ha * 10 + (ThoatTown ? 500 : 0);
}

record KetQuaDem(int Dem, int Ha, int MatMau, int MatTuong);

record DotZombie(int Walker, int Runner, int Tank, string Radio);

enum VatLieu { Dan, Shell, Go, DoAn }

enum DiaDiem { SieuThi, NhaTho, DungCu, TiemSung, CanhSat, BenhVien, TramXang }
