using UnityEngine; using UnityEngine.Rendering.Universal; using System.Linq;
public static partial class KichBan
{
    static bool Gan(float a, float b, float s = .05f) => Mathf.Abs(a - b) < s;
    static void Thu_DiBoVaCamera()
    {
        var n = May.Vat("NguoiChoi", 0, 1); n.AddComponent<DiBo3D>(); var c = May.Vat("Main Camera").AddComponent<CameraTheoSau>(); c.nguoi = n.transform; May.Khung(); May.Giu("w", 1f); Mong(Gan(n.transform.position.z, 4f), "di toi 4 met: " + n.transform.position);
        Mong(Gan(c.transform.position.z, -2f, .1f) && Gan(c.transform.position.y, 4f), "camera sau lung 6, cao 3: " + c.transform.position); May.Giu("d", .75f); Mong(Gan(n.transform.forward.x, 1f), "xoay phai 90 do: " + n.transform.forward);
        May.Giu("w", 1f); Mong(Gan(n.transform.position.x, 4f, .15f) && Gan(n.transform.position.z, 4f, .15f), "di theo huong moi: " + n.transform.position); var f = c.transform.forward; Mong(f.x > .8f && f.y < 0, "camera nhin toi: " + f);
    }
    static void Thu_MatTroi() { var d = May.Vat("Den").AddComponent<MatTroi>(); May.Khung(); May.Chay(15f); Mong(Gan(d.transform.forward.y, -1f), "15 giay chieu thang xuong: " + d.transform.forward); }
    static (GameObject, CameraFollow, GameObject) Pho() { var p = May.Vat("Player", -3); var c = May.Vat("Main Camera", 3.1f, 3).AddComponent<CameraFollow>(); c.player = p.transform; return (p, c, c.gameObject); }
    static void Thu_CameraFollow()
    {
        var (p, c, g) = Pho(); p.AddComponent<PlayerMove>(); May.Khung(); May.Chay(1f); Mong(g.transform.position.x == -3f && g.transform.position.y == 3f, "bam Player: " + g.transform.position); May.Giu("a", 5f);
        Mong(g.transform.position.x == -17f && p.transform.position.x < -27f, "dung o dau pho"); c.dem = true; May.Chay(2f); Mong(g.transform.position.x == 3.1f, "dem ve 3.1"); May.Giu("d", 1f); Mong(g.transform.position.x == 3.1f, "dem dung yen");
    }
    static void Thu_Parallax()
    {
        ParallaxLayer L(string n, float h) { var l = May.Vat(n, 3.1f).AddComponent<ParallaxLayer>(); l.heSo = h; return l; }
        var (p, c, g) = Pho(); p.transform.position = new Vector3(3.1f, 0, 0); var a = L("Troi", 1); var b = L("PhoXa", .8f); var d = L("PhoGan", .5f); foreach (var l in new[] { a, b, d }) l.mayAnh = g.transform; May.Khung(); p.transform.position = new Vector3(-6.9f, 0, 0); May.Chay(2f);
        Mong(Gan(a.transform.position.x, -6.9f, .001f) && Gan(b.transform.position.x, -4.9f, .001f) && Gan(d.transform.position.x, -1.9f, .001f), $"{a.transform.position.x} {b.transform.position.x} {d.transform.position.x}");
    }
    static void Thu_AnhSang()
    {
        var g = May.Vat("Global Light 2D"); var l = g.AddComponent<Light2D>(); var d = g.AddComponent<DayLight>(); var v = May.Vat("Bong"); var b = v.AddComponent<Light2D>(); var f = v.AddComponent<LampFlicker>(); f.troi = d; May.Khung(); Mong(l.intensity == 1f && l.color == Color.white && b.intensity == 0f, "12 AP sang, den tat");
        d.ap = 6; May.Khung(); Mong(Gan(l.intensity, .775f, .001f), "6 AP o giua: " + l.intensity); d.ap = 0; var s = new System.Collections.Generic.HashSet<float>(); for (int i = 0; i < 128; i++) { May.Khung(); s.Add(b.intensity); } Mong(l.color == new Color(.45f, .5f, .85f) && s.Count > 6 && s.All(x => x >= .7f && x <= 1.2f), "chap chon " + s.Count);
    }
}
