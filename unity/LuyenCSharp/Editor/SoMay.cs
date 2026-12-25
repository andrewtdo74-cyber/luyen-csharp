// Sổ trên máy: cộng giờ làm game, gom lỗi, đóng gói để gửi. File này không gọi gì của Unity nên chạy thử được ngoài Unity (unity/test).
using System;
using System.Collections.Generic;
using System.Linq;
using System.Text.RegularExpressions;

namespace LuyenCSharp
{
    [Serializable] public class Gio { public string d; public int s; }
    [Serializable] public class Loi { public string k, loi, o, ma, d; public int n; public long t; }

    /// Một lần gửi. Gửi hỏng thì gửi lại đúng gói này, cùng số "lo", để máy chủ không cộng lỗi hai lần.
    [Serializable] public class Goi
    {
        public string may; public int lo;
        public List<Gio> gio = new List<Gio>(); public List<Loi> loi = new List<Loi>(); public List<string> xong = new List<string>();
    }

    [Serializable] public class Viec { public string id, ten, xong, moc, tenBuoi, ngayBuoi; public int buoi; public bool daHoc; }
    [Serializable] public class BuoiToi { public int buoi; public string ten, ngay, gio; }
    [Serializable] public class TraVe
    {
        public bool ok; public string error; public int xong, tong, loi;
        public List<Viec> viec = new List<Viec>(); public BuoiToi buoiToi = new BuoiToi(); public List<Gio> gio = new List<Gio>();
    }

    [Serializable] public class SoMay
    {
        public const int LoiMoiGoi = 30;
        public string may; public int lo; public bool tamDung;
        public List<Gio> gio = new List<Gio>(), daGui = new List<Gio>();
        public List<Loi> cho = new List<Loi>(); public List<string> xong = new List<string>();
        public Goi dangGui = new Goi();   // lo = 0 nghĩa là không có gói nào đang chờ
        public TraVe xem = new TraVe(); public long lucXem, lucGui; public string ngayGui; public int soLanGui;

        [NonSerialized] double le;                                   // phần lẻ dưới 1 giây
        [NonSerialized] Dictionary<string, DateTime> thay;           // lần cuối thấy mỗi lỗi, xóa khi Unity nạp lại code

        public static string Ngay(DateTime t) => t.ToString("yyyy-MM-dd", System.Globalization.CultureInfo.InvariantCulture);
        public static long Ms(DateTime t) => new DateTimeOffset(t).ToUnixTimeMilliseconds();
        static int Lay(List<Gio> ds, string d) => ds.Find(g => g.d == d)?.s ?? 0;
        static void Dat(List<Gio> ds, string d, int s)
        {
            var g = ds.Find(x => x.d == d);
            if (g == null) ds.Add(new Gio { d = d, s = s }); else g.s = s;
            if (ds.Count > 60) ds.RemoveAt(0);
        }

        public int GiayNgay(DateTime t) => Lay(gio, Ngay(t));
        /// Tổng của mọi máy: số trên mạng cộng phần máy này chưa gửi.
        public int GiayNgayMoiMay(DateTime t) { var d = Ngay(t); return Lay(xem.gio, d) + Math.Max(0, Lay(gio, d) - Lay(daGui, d)); }

        /// Cộng khoảng từ lần hoạt động trước tới bây giờ, tối đa toiDa giây.
        public void CongGio(DateTime truoc, DateTime nay, double toiDa)
        {
            if (tamDung) return;
            var s = Math.Min((nay - truoc).TotalSeconds, toiDa);
            if (s <= 0) return;
            le += s; var chan = (int)le; le -= chan;
            if (chan > 0) Dat(gio, Ngay(nay), Math.Min(86400, GiayNgay(nay) + chan));
        }

        // ---------- Lỗi ----------
        static readonly Regex LoiBienDich = new Regex(@"error (CS\d+): (.*)", RegexOptions.Singleline);
        static readonly Regex DongCode = new Regex(@"\(at (Assets/[^)\r\n]+?):(\d+)\)");
        static readonly Regex TenLoi = new Regex(@"^([A-Za-z_][\w.]*Exception)\b");
        static readonly Regex ThuMucNguoiDung = new Regex(@"([A-Za-z]:)?[\\/](Users|home)[\\/][^\\/\r\n]+", RegexOptions.IgnoreCase);

        /// Lỗi biên dịch. Lỗi chưa sửa thì mỗi lần lưu file Unity báo lại, nhưng chỉ tính 1 lần cho tới khi biên dịch được.
        public bool GhiLoiBienDich(string message, string file, int line, string goc, DateTime nay)
        {
            file = (file ?? "").Replace('\\', '/');
            var m = LoiBienDich.Match(message ?? "");
            return m.Success && file.StartsWith("Assets/") && Ghi(m.Groups[1].Value, m.Groups[2].Value, file, line, goc, nay, double.MaxValue);
        }

        /// Lỗi lúc chạy. Chỉ nhận lỗi có dòng code nằm trong Assets, bỏ lỗi nội bộ của Unity.
        public bool GhiLoiChay(string condition, string stack, string goc, DateTime nay)
        {
            if (string.IsNullOrEmpty(condition) || LoiBienDich.IsMatch(condition)) return false;
            var m = DongCode.Match(stack ?? "");
            if (!m.Success || m.Groups[1].Value.Contains("/LuyenCSharp/")) return false;
            var t = TenLoi.Match(condition);
            // lỗi trong Update lặp mỗi khung hình: còn lặp liên tục thì vẫn là một lần gặp
            return Ghi(t.Success ? t.Groups[1].Value : "LogError", condition, m.Groups[1].Value, int.Parse(m.Groups[2].Value), goc, nay, 60);
        }

        bool Ghi(string ma, string loi, string file, int line, string goc, DateTime nay, double giayGop)
        {
            if (tamDung) return false;
            loi = SachDuongDan(loi.Trim().Split('\n')[0].Trim(), goc);
            if (loi.Length == 0) return false;
            if (loi.Length > 400) loi = loi.Substring(0, 400);
            var k = Khoa(ma + "|" + Regex.Replace(loi, @"-?\d+([.,]\d+)?", "#") + "|" + file);
            thay = thay ?? new Dictionary<string, DateTime>();
            var lap = thay.TryGetValue(k, out var truoc) && (nay - truoc).TotalSeconds < giayGop;
            thay[k] = nay;
            if (lap) return false;
            var x = cho.Find(e => e.k == k);
            if (x == null) { if (cho.Count >= 100) return false; cho.Add(x = new Loi { k = k, ma = ma }); }
            x.loi = loi; x.o = file + ":" + line; x.n++; x.d = Ngay(nay); x.t = Ms(nay);
            return true;
        }

        /// Sổ lỗi nằm trên mạng, nên bỏ đường dẫn thư mục máy và tên người dùng Windows/macOS.
        public static string SachDuongDan(string s, string goc)
        {
            if (!string.IsNullOrEmpty(goc))
            {
                var g = goc.Replace('\\', '/').TrimEnd('/') + "/";
                s = s.Replace(g, "").Replace(g.Replace('/', '\\'), "");
            }
            return ThuMucNguoiDung.Replace(s, "~");
        }

        static string Khoa(string s)
        {
            ulong h = 14695981039346656037UL;
            foreach (var c in s) { h ^= c; h *= 1099511628211UL; }
            return h.ToString("x16");
        }

        // ---------- Gửi ----------
        List<Gio> GioChuaGui() => gio.Where(g => g.s > Lay(daGui, g.d)).Select(g => new Gio { d = g.d, s = g.s }).ToList();
        public bool CoViecGui => dangGui.lo > 0 || cho.Count > 0 || xong.Count > 0 || GioChuaGui().Sum(g => g.s - Lay(daGui, g.d)) >= 60;
        public bool ChoTick => xong.Count > 0 || dangGui.lo > 0 && dangGui.xong.Count > 0;
        public bool DaTick(string id) => xong.Contains(id) || dangGui.lo > 0 && dangGui.xong.Contains(id);
        public int LoiCho => cho.Count + (dangGui.lo > 0 ? dangGui.loi.Count : 0);
        public int LanGuiHomNay(DateTime nay) => ngayGui == Ngay(nay) ? soLanGui : 0;

        public Goi DongGoi()
        {
            if (dangGui.lo == 0)
            {
                dangGui = new Goi { may = may, lo = lo + 1, loi = cho.Take(LoiMoiGoi).ToList(), xong = xong };
                cho = cho.Skip(LoiMoiGoi).ToList(); xong = new List<string>();
            }
            dangGui.gio = GioChuaGui(); // là tổng của ngày nên luôn gửi được số mới nhất
            return dangGui;
        }

        public void GuiXong(TraVe r, DateTime nay)
        {
            foreach (var g in dangGui.gio) Dat(daGui, g.d, g.s);
            lo = dangGui.lo; dangGui = new Goi();
            soLanGui = LanGuiHomNay(nay) + 1; ngayGui = Ngay(nay); lucGui = Ms(nay);
            NhanXem(r, nay);
        }

        public void NhanXem(TraVe r, DateTime nay) { xem = r; lucXem = Ms(nay); }

        /// Máy chủ bảo gói sai dạng: gửi lại cũng vậy, nên bỏ phần lỗi, giữ giờ và việc đã tick.
        public void BoGoiHong() { lo = dangGui.lo; xong.AddRange(dangGui.xong.Where(x => !xong.Contains(x))); dangGui = new Goi(); }

        public void DanhDauXong(string id) { if (!DaTick(id)) xong.Add(id); }
    }
}
