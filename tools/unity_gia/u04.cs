using UnityEngine; using System.Linq;
public static partial class KichBan
{
    static void Thu_NhatDo()
    {
        var n = May.Vat("NguoiNhat").AddComponent<NguoiNhat>(); var h = May.Vat("HopThuong").AddComponent<VatPham>(); h.ten = "Hop go"; var x = May.Vat("XuVang").AddComponent<DongXu>(); x.ten = "Xu vang"; var m = May.Vat("Nam").AddComponent<NamLon>(); m.ten = "Nam";
        n.cacVat = new VatPham[] { h, x, m }; May.Khung(); May.Bam("space", 5); MongLog("Nhat duoc Hop go", "+10 diem, tong 10", "Nhat duoc Xu vang", "To len!", "Nhat duoc Nam"); Mong(n.transform.localScale.x == 1.5f && h == null && x == null && m == null, "to 1.5 lan, ba mon bien mat");
    }
    static Health Bia(string ten, int mau) { var g = May.Vat(ten); g.AddComponent<SpriteRenderer>().color = Color.red; g.AddComponent<HitFlash>(); var h = g.AddComponent<Health>(); h.mauToiDa = mau; return h; }
    static T SungCon<T>(GameObject p, string ten, int st) where T : Weapon, new() { var w = May.Vat(ten, .6f, 0, p.transform).AddComponent<T>(); w.ten = ten; w.satThuong = st; return w; }
    static void Thu_VuKhi()
    {
        var p = May.Vat("Player"); var a = p.AddComponent<PlayerAttack>(); var s = SungCon<Gun>(p, "Pistol", 20); var d = SungCon<MeleeWeapon>(p, "Dao", 20); var r = SungCon<MeleeWeapon>(p, "Riu", 40); a.vuKhi = new Weapon[] { s, d, r }; a.mucTieuThu = Bia("Walker", 60); May.Khung();
        Mong(s.gameObject.activeSelf && !d.gameObject.activeSelf && !r.gameObject.activeSelf, "chi hien pistol"); May.Bam("chuot"); May.Bam("digit2"); May.Bam("chuot"); Mong(!s.gameObject.activeSelf && d.gameObject.activeSelf, "chi hien dao");
        MongLog("Cam Pistol", "Pistol ban, con 35 vien", "Walker con 40/60 mau", "Cam Dao", "Dao chem", "Walker con 20/60 mau");
        a.mucTieuThu = Bia("Walker", 60); May.Khung(); May.Bam("digit3"); May.Bam("chuot", 3); MongLog("Cam Riu", "Riu chem", "Walker con 20/60 mau", "Riu chem", "Walker chet");
    }
    static void Thu_Shotgun()
    {
        var p = May.Vat("Player"); var a = p.AddComponent<PlayerAttack>(); var s = SungCon<Shotgun>(p, "Shotgun", 10); s.soDan = 2; a.vuKhi = new Weapon[] { s }; a.mucTieuThu = Bia("Walker", 60); May.Khung(); May.log.Clear(); May.Bam("chuot");
        MongLog("Shotgun ban, con 1 vien", "Walker con 50/60 mau", "Walker con 40/60 mau", "Walker con 30/60 mau", "Walker con 20/60 mau", "Walker con 10/60 mau", "Walker chet");
        a.mucTieuThu = Bia("Runner", 35); May.Khung(); May.Bam("chuot"); Mong(May.log.Count == 5 && May.log.Last() == "Runner chet", "vien thu 4 ha Runner"); a.mucTieuThu = Bia("Tank", 400); May.Khung(); May.log.Clear(); May.Bam("chuot"); MongLog("Shotgun het dan");
    }
    static void Thu_NhayTuTim() { var w = Bia("Walker", 60); May.Khung(); w.NhanSatThuong(20); Mong(w.GetComponent<SpriteRenderer>().color == Color.white && w.Mau == 40, "nhay trang"); May.Chay(.2f); Mong(w.GetComponent<SpriteRenderer>().color == Color.red, "tro lai do"); }
}
