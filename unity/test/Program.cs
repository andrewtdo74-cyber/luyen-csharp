// Chạy thử phần sổ trên máy và phần gọi mạng ngoài Unity. python3 tools/verify_unity_tool.py chạy file này.
using System;
using System.Linq;
using System.Net;
using System.Text;
using System.Threading;
using LuyenCSharp;
using UnityEngine;

namespace UnityEngine
{
    public static class JsonUtility // bản thay thế cho hàm native của Unity
    {
        static readonly System.Text.Json.JsonSerializerOptions O = new() { IncludeFields = true };
        public static string ToJson(object o) => System.Text.Json.JsonSerializer.Serialize(o, o.GetType(), O);
        public static T FromJson<T>(string s) { try { return System.Text.Json.JsonSerializer.Deserialize<T>(s, O); } catch (System.Text.Json.JsonException e) { throw new ArgumentException(e.Message); } }
    }
}

static class Program
{
    static int hong;
    static void Dung(bool b, string ten) { Console.WriteLine((b ? "OK   " : "HONG ") + ten); if (!b) hong++; }

    static int Main()
    {
        var t = new DateTime(2026, 12, 25, 20, 0, 0); const string goc = "C:/Users/Ten Rieng/ZombieTown";
        var s = new SoMay { may = "abc123def456" };
        for (var i = 0; i < 100; i++) s.CongGio(t.AddSeconds(i * 1.5), t.AddSeconds(i * 1.5 + 1.5), 60);
        Dung(s.GiayNgay(t) == 150, "cộng giờ không rơi phần lẻ");
        s.CongGio(t, t.AddHours(2), 900); Dung(s.GiayNgay(t) == 1050, "rời máy 2 giờ rồi lưu code chỉ cộng 15 phút");
        s.CongGio(t, t.AddHours(-1), 900); Dung(s.GiayNgay(t) == 1050, "đồng hồ máy lùi không làm sai giờ");

        const string cs = "Assets\\_Game\\A.cs(3,5): error CS1002: ; expected";
        Dung(s.GhiLoiBienDich(cs, "Assets\\_Game\\A.cs", 3, goc, t), "bắt lỗi biên dịch");
        Dung(!s.GhiLoiBienDich(cs, "Assets/_Game/A.cs", 3, goc, t.AddMinutes(30)) && s.cho[0].n == 1, "lỗi chưa sửa thì không đếm lại");
        const string st = "WalkerMove.Update () (at Assets/_Game/Scripts/WalkerMove.cs:12)";
        for (var i = 0; i < 600; i++) s.GhiLoiChay("NullReferenceException: Object reference not set", st, goc, t.AddSeconds(i / 60.0));
        Dung(s.cho.Count == 2 && s.cho[1].n == 1 && s.cho[1].ma == "NullReferenceException" && s.cho[1].o == "Assets/_Game/Scripts/WalkerMove.cs:12", "lỗi lặp mỗi khung hình là 1 lần gặp");
        s.GhiLoiChay("NullReferenceException: Object reference not set", st, goc, t.AddMinutes(5)); Dung(s.cho[1].n == 2, "gặp lại sau đó thì đếm thêm");
        Dung(!s.GhiLoiChay("Loi noi bo", "UnityEditor.X () (at /home/bokken/X.cs:1)", goc, t) && !s.GhiLoiChay("x", "", goc, t), "bỏ lỗi nội bộ Unity");
        s.GhiLoiChay(@"Khong mo duoc C:\Users\Ten Rieng\ZombieTown\Assets\a.txt va D:\Users\Ten Rieng\b.txt", st, goc, t);
        Dung(!s.cho[2].loi.Contains("Rieng"), "bỏ tên người dùng: " + s.cho[2].loi);

        var g = s.DongGoi(); Dung(g.lo == 1 && g.loi.Count == 3 && s.cho.Count == 0 && g.gio[0].s == 1050, "đóng gói");
        s.GhiLoiChay("Loi moi", st, goc, t); s.CongGio(t, t.AddSeconds(30), 60);
        s = JsonUtility.FromJson<SoMay>(JsonUtility.ToJson(s)); // tắt Unity giữa lúc đang gửi rồi mở lại
        g = s.DongGoi(); Dung(g.lo == 1 && g.loi.Count == 3 && s.cho.Count == 1 && g.gio[0].s == 1080, "gửi lại đúng gói cũ, giờ là số mới");
        s.DanhDauXong("mau"); s.DanhDauXong("mau"); Dung(s.xong.Count == 1 && s.DaTick("mau"), "tick một lần");

        // máy chủ giả: lần đầu trả trang lỗi, lần sau nhận
        var http = new HttpListener(); http.Prefixes.Add("http://localhost:18765/"); http.Start(); var than = "";
        new Thread(() =>
        {
            for (var i = 0; i < 2; i++)
            {
                var c = http.GetContext(); than = new System.IO.StreamReader(c.Request.InputStream).ReadToEnd();
                var b = Encoding.UTF8.GetBytes(i == 0 ? "<html>loi" : "{\"ok\":true,\"xong\":2,\"tong\":58,\"viec\":[{\"id\":\"mau\",\"ten\":\"Máu\",\"buoi\":3,\"daHoc\":false}],\"buoiToi\":null,\"gio\":[{\"d\":\"2026-12-25\",\"s\":1500}],\"loi\":3}");
                c.Response.StatusCode = i == 0 ? 502 : 200; c.Response.OutputStream.Write(b); c.Response.Close();
            }
        }) { IsBackground = true }.Start();
        MayChu.DiaChi = "http://localhost:18765";
        var r = MayChu.Goi(g, default).Result; Dung(!r.Duoc && r.loi.Contains("502"), "máy chủ lỗi: " + r.loi);
        r = MayChu.Goi(s.DongGoi(), default).Result; Dung(r.Duoc && than.Contains("\"lo\":1"), "gửi được");
        s.GuiXong(r.tra, t);
        Dung(s.lo == 1 && s.dangGui.lo == 0 && s.GiayNgayMoiMay(t) == 1500 && s.CoViecGui && s.LanGuiHomNay(t) == 1, "sau khi gửi");
        s.CongGio(t, t.AddSeconds(20), 60); Dung(s.GiayNgayMoiMay(t) == 1520, "giờ mọi máy cộng phần chưa gửi");
        http.Stop(); r = MayChu.Goi(null, default).Result; Dung(!r.Duoc && r.loi != null, "mất mạng: " + r.loi);
        return hong;
    }
}
