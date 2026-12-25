// BAN: Health 3
using UnityEngine; using System.Linq;
public static partial class KichBan
{
    static void Thu_HangRao() { May.Vat("HangRao").AddComponent<HangRao>(); May.Khung(); var c = May.vat.Where(v => v.name.StartsWith("Cot")).ToArray(); Mong(c.Length == 6 && c[0].transform.position.x == -4f && c[5].transform.position.x == 3.5f, "6 cot tu -4 toi 3.5"); }
    static void Thu_BomBong()
    {
        var b = May.Vat("Bong").AddComponent<BongBay>(); var m = May.Vat("MayBom").AddComponent<MayBom>(); m.bong = b; May.Khung(); May.Bam("space", 2);
        MongLog("Bom lan 1", "Bong to 1.25", "Bom lan 2", "Bong to 1.5"); May.Bam("space", 4); Mong(May.log.TakeLast(2).SequenceEqual(new[] { "Bom lan 6", "Bum! Bong no" }), "lan 6 thi no"); May.log.Clear(); May.Bam("space", 2); MongLog();
    }
    static void Thu_BomNuaMet() { var b = May.Vat("Bong").AddComponent<BongBay>(); var m = May.Vat("MayBom").AddComponent<MayBom>(); m.bong = b; m.moiLanBom = .5f; May.Khung(); May.Bam("space", 3); Mong(May.log.Last() == "Bum! Bong no" && b == null, "0.5 thi 3 lan no"); }
    static Health Nguoi(string n, int mau, Color c)
    {
        var g = May.Vat(n); var h = g.AddComponent<Health>(); h.mauToiDa = mau; var s = g.AddComponent<SpriteRenderer>(); s.color = c; var f = g.AddComponent<HitFlash>(); f.hinh = s; h.nhay = f; return h;
    }
    static void Thu_MauVaNhay()
    {
        var p = Nguoi("Player", 100, Color.white); var w = Nguoi("Walker", 60, Color.red); var t = May.Vat("GameManager").AddComponent<DamageTester>(); t.player = p; t.walker = w; May.Khung();
        May.Bam("j"); Mong(w.GetComponent<SpriteRenderer>().color == Color.white, "vua trung thi trang"); May.Chay(.2f); Mong(w.GetComponent<SpriteRenderer>().color == Color.red, "0.1 giay sau tro ve do");
        May.Bam("j", 2); MongLog("Walker con 40/60 mau", "Walker con 20/60 mau", "Walker chet"); Mong(w == null, "Walker bien mat"); May.Bam("j", 3); MongLog();
        May.Bam("k", 10); Mong(p == null && May.log.Last() == "Player chet", "K 10 lan thi chet");
    }
    static void Thu_WallBiDanh()
    {
        var w = May.Vat("Walker", 6); var mv = w.AddComponent<WalkerMove>(); var wh = May.Vat("ThanhMau"); wh.transform.localScale = new Vector3(2, .2f, 1); var h = wh.AddComponent<WallHealth>(); h.walker = mv;
        May.Chay(4.9f); Mong(wh.transform.localScale.x == 2f, "chua toi thi chua mat"); May.Chay(10.1f); Mong(Mathf.Abs(wh.transform.localScale.x - 1.5f) < .02f, "sau 10 giay mat 50 mau, thanh con 1.5: " + wh.transform.localScale.x);
        Object.Destroy(w); May.Khung(); float x = wh.transform.localScale.x; May.Chay(3); Mong(wh.transform.localScale.x == x && May.log.Count == 0, "Walker chet thi dung, khong loi");
    }
    static void Thu_BangGac()
    {
        var p = Nguoi("Player", 100, Color.white); var u = p.gameObject.AddComponent<BandageUser>(); u.player = p; May.Khung(); May.Bam("h"); MongLog("Mau dang day"); p.NhanSatThuong(20); May.log.Clear(); May.Bam("h"); MongLog("Player hoi mau: 100/100", "Con 1 bang gac");
        p.NhanSatThuong(60); May.log.Clear(); May.Bam("h", 2); MongLog("Player hoi mau: 65/100", "Con 0 bang gac", "Het bang gac");
    }
    static void Thu_Thuoc() { var s = May.Vat("Thuoc").AddComponent<StreetRuler>(); s.Goi("OnDrawGizmos"); Mong(Gizmos.soDoan == 15, "15 vach"); }
}
