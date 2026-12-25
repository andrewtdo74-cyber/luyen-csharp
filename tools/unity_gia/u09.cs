using UnityEngine; using UnityEngine.InputSystem; using UnityEngine.Rendering.Universal; using System.Linq;
public static partial class KichBan
{
    static bool Gan(float a, float b, float s = .05f) => Mathf.Abs(a - b) < s;
    static void Thu_NhatKy()
    {
        var a = May.Vat("Thu"); a.AddComponent<NhatKy>(); var b = May.Vat("Thu2"); b.AddComponent<NhatKy>(); May.Khung(); May.Khung(); MongLog("Thu: Awake", "Thu: OnEnable", "Thu2: Awake", "Thu2: OnEnable", "Thu: Start", "Thu2: Start", "Thu: Update lan dau", "Thu2: Update lan dau");
        a.GetComponent<NhatKy>().enabled = false; a.GetComponent<NhatKy>().enabled = true; May.Khung(); UnityEngine.Object.Destroy(b); May.Khung(); Mong(string.Join(",", May.log) == "Thu: OnDisable,Thu: OnEnable,Thu2: OnDisable,Thu2: OnDestroy", string.Join(",", May.log));
    }
    static void Thu_DenVaXe()
    {
        var g = May.Vat("DenGiaoThong", 3, 1); SpriteRenderer B(string n) => May.Vat(n, 0, 0, g.transform).AddComponent<SpriteRenderer>(); var d = g.AddComponent<DenGiaoThong>(); d.bongDo = B("Do"); d.bongVang = B("Vang"); d.bongXanh = B("Xanh"); string Mau() => (d.bongXanh.enabled ? "x" : "") + (d.bongVang.enabled ? "v" : "") + (d.bongDo.enabled ? "d" : "");
        var x = May.Vat("Xe", -9, -1.5f); x.AddComponent<XeChay>().den = d; May.Khung(); string s = Mau(); May.Chay(2.5f); s += Mau(); May.Chay(1f); s += Mau(); Mong(Gan(x.transform.position.x, 1.35f, .2f), "xe dung sat vach: " + x.transform.position.x); May.Chay(1f); s += Mau(); May.Chay(2f); s += Mau(); Mong(x.transform.position.x < 1.5f, "van dung"); May.Chay(1f); s += Mau(); Mong(s == "xxvddx", s); Mong(x.transform.position.x > 2f, "den xanh thi di");
        d.enabled = false; May.Chay(3f); Mong(Mau() == "v" || Mau() == "d", "tat component van doi mau: " + Mau()); g.SetActive(false); s = Mau(); May.Chay(4.3f); Mong(Mau() == s, "tat vat thi dung"); d.enabled = true; g.SetActive(true); May.Khung(); Mong(Mau() == "x", "bat lai tu dau");
    }
    static GameObject MayAnh(float x, float y) { var g = May.Vat("Main Camera"); g.transform.position = new Vector3(x, y, -10); Camera.main = g.AddComponent<Camera>(); return g; }
    static void Chuot(float x) => Mouse.viTri = new Vector2((x - Camera.main.transform.position.x) / (5 * 16f / 9f) * 960 + 960, 540);
    static (GameObject p, WaveSpawner s, Gun g, MeleeWeapon d, WallHealth w) Dem1()
    {
        MayAnh(3.1f, 3); var w = May.Vat("ThanhMau").AddComponent<WallHealth>(); var z = May.Vat("Walker"); z.laMau = true; z.AddComponent<SpriteRenderer>(); z.AddComponent<HitFlash>(); z.AddComponent<Health>(); z.AddComponent<WalkerAttack>(); var v = z.AddComponent<WalkerMove>();
        var s = May.Vat("GameManager").AddComponent<WaveSpawner>(); s.mauWalker = v; s.wall = w; s.cacDot = new[] { new DotZombie { giayBatDau = 0, soLuong = 3 }, new DotZombie { giayBatDau = 14, soLuong = 5 } };
        var p = May.Vat("Player", -3); var h = p.AddComponent<Health>(); h.mauToiDa = 100; s.player = h; p.AddComponent<PlayerFacing>(); var a = p.AddComponent<PlayerAttack>(); var g = May.Vat("Sung", .1f, .25f, p.transform).AddComponent<Gun>(); g.ten = "Pistol"; var n = May.Vat("DauNong", .3f, 0, g.transform); g.dauNong = n.transform; var b = May.Vat("Dan"); b.laMau = true; g.mauDan = b.AddComponent<Bullet>();
        var d = May.Vat("Dao", .1f, .25f, p.transform).AddComponent<MeleeWeapon>(); d.ten = "Dao"; d.tam = 1.5f; d.donMoiGiay = 2; a.vuKhi = new Weapon[] { g, d }; a.spawner = s; Chuot(9); return (p, s, g, d, w);
    }
    static int Dem(string ten) => May.vat.Count(v => !v.daXoa && !v.laMau && v.name == ten);
    static int SoDong(string dau) => May.log.Count(l => l.StartsWith(dau));
    static void Thu_MauNgaySauKhiTao() { var z = May.Vat("Walker"); z.laMau = true; var h = z.AddComponent<Health>(); May.Khung(); Mong(UnityEngine.Object.Instantiate(h).Mau == 60, "Awake dat mau ngay"); }
    static void Thu_BanSung()
    {
        var (p, s, g, d, w) = Dem1(); May.Khung(); for (int i = 0; i < 128; i++) May.Bam("chuot"); Mong(SoDong("Pistol ban") == 12, "4 giay ban 12 phat: " + SoDong("Pistol ban")); May.Bam("chuot", 20); Mong(May.log.Contains("Het bang, bam R"), "het bang");
        int n = SoDong("Pistol ban"); May.Bam("r"); May.Bam("chuot", 30); Mong(SoDong("Pistol ban") == n, "dang nap khong ban"); May.Chay(.4f); Mong(May.log.Contains("Nap xong, 12/12"), "nap xong"); May.Bam("chuot"); Mong(SoDong("Pistol ban") == n + 1, "ban lai duoc");
        May.Bam("r"); May.Bam("digit2"); May.Chay(2f); Mong(SoDong("Nap xong") == 1, "doi dao thi huy nap"); May.Bam("chuot"); Mong(May.log.Last() == "Dao chem", "dao chem khong khi"); May.Bam("r"); May.Bam("digit1"); May.Bam("r"); May.Chay(1.3f); Mong(SoDong("Nap xong") == 2 && May.log.Last() == "Nap xong, 12/11", "khong ket: " + May.log.Last());
    }
    static void Thu_ThangDem1()
    {
        var (p, s, g, d, w) = Dem1(); May.Khung(); for (int i = 0; i < 64 * 45 / 2; i++) { if (SoDong("Thang") > 0) break; bool co = s.GanNhat(p.transform.position) != null; if (May.log.LastOrDefault() == "Het bang, bam R") { May.Bam("r"); May.Chay(1.3f); } else if (co) May.Bam("chuot"); else May.Chay(1f / 32); }
        Mong(SoDong("Pistol ban") == 24 && SoDong("Thang dem 1!") == 1 && w.Mau == 200, $"ban {SoDong("Pistol ban")} wall {w.Mau} thang {SoDong("Thang")}"); May.Chay(3f); Mong(SoDong("Thang") == 1 && Dem("Dan(Clone)") == 0, "dan tu xoa");
    }
    static void Thu_DanBay()
    {
        var (p, s, g, d, w) = Dem1(); g.gameObject.GetComponent<Gun>(); Chuot(-6); May.Khung(); May.Khung(); var b = g.mauDan; var v = UnityEngine.Object.Instantiate(b, g.dauNong.position, Quaternion.identity); v.Bay(Mathf.Sign(g.transform.lossyScale.x)); float x = v.transform.position.x; May.Chay(.5f); Mong(Gan(v.transform.position.x, x - 12.5f, .01f), "bay sang trai"); May.Chay(.6f); Mong(v == null, "xoa sau 1 giay");
    }
    static void Thu_HoangHon()
    {
        var (p, s, g, d, w) = Dem1(); var c = Camera.main.gameObject.AddComponent<CameraFollow>(); c.player = p.transform; var l = May.Vat("Den"); l.AddComponent<Light2D>(); var t = l.AddComponent<DayLight>(); var h = s.gameObject.AddComponent<DuskTimer>(); h.spawner = s; h.mayAnh = c; h.troi = t; May.Khung(); Mong(t.ap == 0 && !s.enabled && !c.dem, "bat dau hoang hon");
        May.Chay(9.5f); Mong(SoDong("Dem xuong sau") == 10 && Dem("Walker(Clone)") == 0 && Gan(Camera.main.transform.position.x, -3), "10 giay chua co zombie"); May.Chay(1f); Mong(c.dem && Dem("Walker(Clone)") == 3 && May.log.Contains("Dem bat dau"), "dem bat dau: " + Dem("Walker(Clone)")); May.Chay(14f); Mong(Dem("Walker(Clone)") == 8, "dot 2");
    }
}
