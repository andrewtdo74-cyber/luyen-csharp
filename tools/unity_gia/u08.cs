using UnityEngine; using UnityEngine.InputSystem; using System.Linq;
public static partial class KichBan
{
    static bool Gan(float a, float b, float s = .05f) => Mathf.Abs(a - b) < s;
    static GameObject MayAnh(float x = 0, float y = 0) { var g = May.Vat("Main Camera", x, y); g.transform.position = new Vector3(x, y, -10); Camera.main = g.AddComponent<Camera>(); return g; }
    static void Chuot(float x) => Mouse.viTri = new Vector2((x - Camera.main.transform.position.x) / (5 * 16f / 9f) * 960 + 960, 540);
    static void Thu_ConTroVaKeDuoi()
    {
        MayAnh(); Mouse.viTri = new Vector2(1440, 810); var c = May.Vat("ConTro"); c.AddComponent<ConTro>(); var k = May.Vat("KeDuoi", -5); k.AddComponent<KeDuoi>().muc = c.transform; May.Khung(); Mong(Gan(c.transform.position.x, 4.44f) && Gan(c.transform.position.y, 2.5f) && c.transform.position.z == 0f, "chuot " + c.transform.position);
        var p = k.transform.position; May.Chay(1f); Mong(Gan(Vector3.Distance(p, k.transform.position), 3f, .01f), "dung 3 unit moi giay"); May.Chay(6f); Mong(Gan(Vector3.Distance(c.transform.position, k.transform.position), 1f), "dung cach 1");
    }
    static void Thu_ThapVaPhao()
    {
        var m = May.Vat("Muc", -2, 2); var h = May.Vat("Thap"); h.AddComponent<ThapXoay>().muc = m.transform; var p = May.Vat("Phao", 5, 2); p.AddComponent<PhaoNoi>(); float lo = 9, hi = -9; for (int i = 0; i < 200; i++) { May.Khung(); lo = Mathf.Min(lo, p.transform.position.y); hi = Mathf.Max(hi, p.transform.position.y); }
        Mong(Gan(h.transform.right.x, -.707f, .01f) && Gan(h.transform.right.y, .707f, .01f), "nong chi 135 do " + h.transform.right); Mong(Gan(lo, 1.5f, .01f) && Gan(hi, 2.5f, .01f), $"phao {lo} {hi}");
    }
    static (GameObject, WaveSpawner, Gun, MeleeWeapon, Health) Dem1()
    {
        MayAnh(3.1f, 3); var w = May.Vat("ThanhMau").AddComponent<WallHealth>(); var z = May.Vat("Walker"); z.laMau = true; z.AddComponent<SpriteRenderer>(); z.AddComponent<HitFlash>(); z.AddComponent<Health>(); z.AddComponent<WalkerAttack>(); z.AddComponent<ZombieSway>(); var d = z.AddComponent<WalkerMove>();
        var s = May.Vat("GameManager").AddComponent<WaveSpawner>(); s.mauWalker = d; s.wall = w; s.cacDot = new[] { new DotZombie { giayBatDau = 0, soLuong = 3 }, new DotZombie { giayBatDau = 14, soLuong = 5 } };
        var p = May.Vat("Player", -3); var h = p.AddComponent<Health>(); h.mauToiDa = 100; p.AddComponent<PlayerFacing>(); var a = p.AddComponent<PlayerAttack>(); var g = May.Vat("Sung", .1f, .25f, p.transform).AddComponent<Gun>(); g.ten = "Pistol"; var m = May.Vat("Dao", .1f, .25f, p.transform).AddComponent<MeleeWeapon>(); m.ten = "Dao"; m.tam = 1.5f; a.vuKhi = new Weapon[] { g, m }; a.spawner = s; return (p, s, g, m, h);
    }
    static void Thu_HuongMat()
    {
        var (p, s, g, m, h) = Dem1(); Chuot(6); May.Khung(); May.Chay(10f); May.Bam("chuot"); Mong(g.soDan == 35 && p.GetComponent<PlayerFacing>().HuongMat == 1, "ban ben phai"); Chuot(-5); May.Khung(); May.Bam("chuot"); Mong(g.soDan == 35 && p.transform.localScale.x == -1f && g.transform.position.x < -3f, "quay trai thi truot, sung lat theo: " + g.transform.position);
    }
    static void Thu_WalkerDanh()
    {
        var (p, s, g, m, h) = Dem1(); Chuot(9); May.Khung(); May.Chay(15f); foreach (var v in May.vat.Where(v => v.name == "Walker(Clone)" && !v.laMau).Skip(1).ToArray()) { UnityEngine.Object.Destroy(v); }
        var w = May.vat.First(v => v.name == "Walker(Clone)" && !v.daXoa); w.GetComponent<WalkerAttack>().player = h; May.Khung(); Mong(h.Mau == 100, "xa thi khong mat mau"); p.transform.position = w.transform.position + new Vector3(-.5f, 0, 0); May.Chay(3.5f); Mong(h.Mau == 60, "4 don trong 3.5 giay: " + h.Mau); p.transform.position = new Vector3(-3, 0, 0); May.Chay(3f); Mong(h.Mau == 60, "lui xa thi thoi");
        p.transform.position = w.transform.position + new Vector3(-.5f, 0, 0); May.Chay(7f); Mong(May.log.Contains("Player chet"), "chet");
    }
    static void Thu_LacLu() { var z = May.Vat("Walker", 6); z.AddComponent<ZombieSway>(); z.AddComponent<WalkerMove>(); float hi = 0, lo = 9; for (int i = 0; i < 128; i++) { May.Khung(); hi = Mathf.Max(hi, z.transform.position.y); lo = Mathf.Min(lo, z.transform.position.y); } Mong(lo >= 0 && Gan(hi, .06f, .001f) && Gan(z.transform.position.x, 4f), $"{lo} {hi} {z.transform.position.x}"); }
    static void Thu_Loot()
    {
        var l = May.Vat("Tu").AddComponent<LootRoller>(); l.bang = new[] { new MonLoot { ten = "thuc an", trongSo = 5, itNhat = 1, nhieuNhat = 2 }, new MonLoot { ten = "bang gac", trongSo = 3 }, new MonLoot { ten = "dan 9mm", trongSo = 2, itNhat = 3, nhieuNhat = 6 } };
        int[] d = new int[3]; for (int i = 0; i < 10000; i++) d[System.Array.IndexOf(l.bang, l.BocMot())]++; Mong(Gan(d[0], 5000, 200) && Gan(d[1], 3000, 200) && Gan(d[2], 2000, 200), string.Join(" ", d)); May.Khung(); May.Bam("e", 200); Mong(May.log.Contains("Tim thay 6 dan 9mm") && May.log.Contains("Tim thay 3 dan 9mm") && !May.log.Contains("Tim thay 7 dan 9mm") && !May.log.Contains("Tim thay 2 bang gac"), "so luong");
        l.Goi("ThuNghiem"); Mong(May.log.Count(x => x.EndsWith(" lan")) == 3, "ContextMenu in 3 dong");
    }
}
