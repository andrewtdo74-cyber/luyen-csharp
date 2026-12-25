using UnityEngine; using System.Linq;
public static partial class KichBan
{
    static GameObject MayAnh(float tiLe) { var g = May.Vat("Main Camera"); var c = g.AddComponent<Camera>(); c.aspect = tiLe; Camera.main = c; return g; }
    static void Thu_KhungNhin() { MayAnh(16f / 9f).AddComponent<KhungNhin>(); May.Khung(); MongLog("Nhin thay 17.8 x 10.0 unit"); May.Moi(); MayAnh(1.6f).AddComponent<KhungNhin>(); May.Khung(); MongLog("Nhin thay 16.0 x 10.0 unit"); }
    static void Thu_XuXoay()
    {
        var g = May.Vat("Xu"); var h = g.AddComponent<SpriteRenderer>(); var x = g.AddComponent<XuXoay>(); x.cacHinh = Enumerable.Range(0, 4).Select(i => new Sprite { name = "_" + i }).ToArray(); var thay = new System.Collections.Generic.List<string>();
        for (int i = 0; i < 64; i++) { May.Khung(); if (thay.LastOrDefault() != h.sprite.name) thay.Add(h.sprite.name); } Mong(string.Join(" ", thay) == "_0 _1 _2 _3 _0 _1 _2 _3", string.Join(" ", thay));
    }
    static void Thu_CameraSetup()
    {
        foreach (var (tl, size) in new[] { (16f / 9f, 5.01f), (1.6f, 5.56f) }) { May.Moi(); var g = MayAnh(tl); g.AddComponent<CameraSetup>(); May.Khung(); var c = g.GetComponent<Camera>(); float s = c.orthographicSize;
            Mong(Mathf.Abs(s - size) < .01f, "size " + s); Mong(Mathf.Abs(g.transform.position.x + s * tl - 12f) < .001f && Mathf.Abs(g.transform.position.x - s * tl + 5.8f) < .001f && Mathf.Abs(g.transform.position.y - s + 2f) < .001f && g.transform.position.z == -10f, "ba mep dung: " + g.transform.position); }
    }
    static void Thu_TownBuilder()
    {
        var m = May.Vat("Nha"); m.laMau = true; var b = May.Vat("GameManager").AddComponent<TownBuilder>(); b.mauNha = m.AddComponent<SpriteRenderer>(); Sprite S(string n) => new Sprite { name = n };
        b.benTrai = new[] { S("front_supermarket"), S("front_church"), S("front_gun"), S("front_police") }; b.benPhai = new[] { S("front_hardware"), S("front_gas"), S("front_hospital") }; May.Khung();
        string kq = string.Join(" ", May.vat.Where(v => v.name.StartsWith("front_")).OrderBy(v => v.transform.position.x).Select(v => $"{v.name.Substring(6)}:{v.transform.position.x}")); Mong(kq == "police:-23 gun:-18 church:-13 supermarket:-8 hardware:2 gas:7 hospital:12", kq);
    }
}
