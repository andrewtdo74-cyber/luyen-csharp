using UnityEngine; using System.Linq; using UnityEngine.SceneManagement;
public static partial class KichBan
{
    static (GioHung, TroChoi) Tao()
    {
        var g = May.Vat("Gio").AddComponent<GioHung>(); var m = May.Vat("Tao"); m.laMau = true; var q = m.AddComponent<QuaTao>();
        var c = May.Vat("TroChoi").AddComponent<TroChoi>(); c.mauTao = q; c.gio = g.transform; return (g, c);
    }
    static int Dem(string ten) => May.vat.Count(v => !v.daXoa && v.name == ten);
    static void Thu_HungTao()
    {
        var (g, c) = Tao(); May.Khung(); Mong(Dem("Tao(Clone)") == 1, "khung dau tha 1 qua"); May.Chay(3.6f); Mong(Dem("Tao(Clone)") <= 3 && GUI.nhan.Contains("Mang 1"), "roi 2 qua: " + GUI.nhan);
        May.Chay(3f); Mong(GUI.nhan.Contains("Thua! Bam R"), GUI.nhan); int n = SceneManager.soLanTai; May.Bam("r"); Mong(SceneManager.soLanTai == n + 1, "nap lai man");
        May.Moi(); (g, c) = Tao(); c.beRong = 0; May.Chay(14f); Mong(GUI.nhan.Contains("Diem 10/10") && GUI.nhan.Contains("Thang!") && !GUI.nhan.Contains("Thua"), GUI.nhan);
        May.Giu("d", 2f); Mong(g.transform.position.x == 6f, "gio dung o mep 6");
    }
    static (WaveSpawner, WallHealth) Dem1()
    {
        var w = May.Vat("ThanhMau").AddComponent<WallHealth>(); var z = May.Vat("Walker"); z.laMau = true; z.AddComponent<SpriteRenderer>(); z.AddComponent<HitFlash>(); z.AddComponent<Health>(); var d = z.AddComponent<WalkerMove>();
        var s = May.Vat("GameManager").AddComponent<WaveSpawner>(); s.mauWalker = d; s.wall = w; s.cacDot = new[] { new DotZombie { giayBatDau = 0, soLuong = 3 }, new DotZombie { giayBatDau = 14, soLuong = 5 } }; return (s, w);
    }
    static void Thu_HaiConPhaWall()
    {
        var w = May.Vat("ThanhMau").AddComponent<WallHealth>(); for (int i = 0; i < 2; i++) { var z = May.Vat("Walker", 1).AddComponent<WalkerMove>(); z.wall = w; }
        May.Khung(); May.Chay(19.8f); Mong(w.Mau > 0 && w.Mau < 4, "19.8 giay con " + w.Mau); May.Chay(.4f); MongLog("Wall sap");
    }
    static void Thu_Dem1DeYen()
    {
        var (s, w) = Dem1(); May.Khung(); Mong(Dem("Walker(Clone)") == 3, "dot 1 co 3"); May.Chay(12f); Mong(w.Mau == 200, "chua toi wall"); May.Chay(2.2f); Mong(Dem("Walker(Clone)") == 8, "dot 2 them 5");
        float gio = Time.time; while (w.Mau > 0) { May.Khung(); gio = Time.time; } Mong(gio > 25 && gio < 29, $"wall sap luc {gio:F1}");
    }
    static void Thu_ThangDem1()
    {
        var (s, w) = Dem1(); var p = May.Vat("Player", -3); var a = p.AddComponent<PlayerAttack>(); var g = May.Vat("Sung", .7f, 0, p.transform).AddComponent<Gun>(); g.ten = "Pistol"; a.vuKhi = new Weapon[] { g }; a.spawner = s; May.Khung(); int phat = 0;
        May.Bam("chuot"); Mong(g.soDan == 36, "ngoai tam thi khong ban"); for (int i = 0; i < 64 * 40; i++) { if (i % 32 == 0) { int t = g.soDan; May.Bam("chuot"); phat += t - g.soDan; } else May.Khung(); }
        Mong(phat == 24 && g.soDan == 12, "24 vien, con 12: " + phat); Mong(May.log.Count(l => l == "Thang dem 1!") == 1, "thang mot lan"); Mong(w.Mau == 200, "wall con " + w.Mau);
    }
}
