// Chạy ngầm trong Unity Editor: tính giờ làm game, bắt lỗi Console, gửi gộp lên dashboard.
// Không đụng tới scene, asset hay bản build của game.
using System;
using System.IO;
using System.Threading;
using System.Threading.Tasks;
using UnityEditor;
using UnityEditor.Compilation;
using UnityEngine;

namespace LuyenCSharp
{
    [InitializeOnLoad]
    public static class TheoDoi
    {
        // Kho Vercel Blob miễn phí chỉ cho 2.000 lần ghi mỗi tháng, dùng chung với tiến độ học, nên đừng giảm các số này.
        const double GuiCachNhau = 20 * 60;
        const int TuGuiMoiNgay = 15, GuiMoiNgay = 30;
        const double NghiTay = 5 * 60, KhungToiDa = 60, VietCodeToiDa = 15 * 60;
        const string KhoaTruoc = "LuyenCSharp.truoc";

        public static SoMay So { get; private set; }
        public static string TrangThai { get; private set; } = "";
        public static bool DangGui => viec != null;
        public static event Action ThayDoi;

        static readonly string Goc = Path.GetDirectoryName(Application.dataPath).Replace('\\', '/');
        static readonly string FileSo = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData), "LuyenCSharp", "so-" + Hash128.Compute(Goc) + ".json");
        static DateTime truoc, codeCuoi, lanQuet, lanLuu, choToi = DateTime.MinValue;
        static double nhip; static bool dangMo, canLuu;
        static Task<KetQua> viec; static bool viecLaGui; static CancellationTokenSource huy;

        static TheoDoi()
        {
            if (Application.isBatchMode) return; // tiến trình phụ của Unity (nhập asset, build tự động)
            Nap();
            var nay = DateTime.Now;
            truoc = long.TryParse(SessionState.GetString(KhoaTruoc, ""), out var tk) ? new DateTime(tk) : nay;
            codeCuoi = truoc; dangMo = DangMo; lanLuu = lanQuet = nay;
            EditorApplication.update += Nhip;
            Application.logMessageReceived += (c, s, loai) => { if (loai != LogType.Log && loai != LogType.Warning) DaGhi(So.GhiLoiChay(c, s, Goc, DateTime.Now)); };
            CompilationPipeline.assemblyCompilationFinished += (_, ds) =>
            {
                foreach (var m in ds) if (m.type == CompilerMessageType.Error) DaGhi(So.GhiLoiBienDich(m.message, m.file, m.line, Goc, DateTime.Now));
            };
            AssemblyReloadEvents.beforeAssemblyReload += () => { huy?.Cancel(); SessionState.SetString(KhoaTruoc, truoc.Ticks.ToString()); Luu(); };
            EditorApplication.quitting += LucThoat;
        }

#if UNITY_6000_0_OR_NEWER
        static bool DangMo => EditorApplication.isFocused;
#else
        static bool DangMo => UnityEditorInternal.InternalEditorUtility.isApplicationActive;
#endif

        static void DaGhi(bool moi) { if (moi) { canLuu = true; ThayDoi?.Invoke(); } }

        // ---------- Mỗi giây một nhịp ----------
        static void Nhip()
        {
            if (viec != null && viec.IsCompleted) NhanKetQua();
            if (EditorApplication.timeSinceStartup - nhip < 1) return;
            nhip = EditorApplication.timeSinceStartup;
            var nay = DateTime.Now;
            TinhGio(nay);
            if (canLuu && (nay - lanLuu).TotalSeconds > 30) Luu();
            TuGui(nay);
        }

        static void TinhGio(DateTime nay)
        {
            var mo = DangMo;
            if (!mo || !dangMo) // đang ở cửa sổ khác, hoặc vừa quay lại: chỉ tính khi có lưu file .cs (viết code trong Rider)
            {
                if (mo || (nay - lanQuet).TotalSeconds >= 30)
                {
                    lanQuet = nay;
                    var luc = CodeMoiNhat(nay);
                    if (luc > codeCuoi && luc > truoc) { Cong(luc, VietCodeToiDa); codeCuoi = luc; }
                }
                if (mo) truoc = nay;
            }
            else if (MayTinh.GiayNghiTay() < NghiTay) Cong(nay, KhungToiDa);
            else truoc = nay;
            dangMo = mo;
        }

        static void Cong(DateTime nay, double toiDa) { So.CongGio(truoc, nay, toiDa); truoc = nay; canLuu = true; }

        static DateTime CodeMoiNhat(DateTime nay)
        {
            var max = DateTime.MinValue;
            try
            {
                foreach (var f in Directory.EnumerateFiles(Application.dataPath, "*.cs", SearchOption.AllDirectories))
                { var t = File.GetLastWriteTime(f); if (t > max && t <= nay) max = t; }
            }
            catch (IOException) { /* thư mục đang đổi, lần sau quét lại */ }
            catch (UnauthorizedAccessException) { }
            return max;
        }

        // ---------- Gửi ----------
        static void TuGui(DateTime nay)
        {
            if (viec != null || nay < choToi || !So.CoViecGui) return;
            var n = So.LanGuiHomNay(nay); var cach = (SoMay.Ms(nay) - So.lucGui) / 1000.0;
            if (So.ChoTick ? n < GuiMoiNgay && cach > 10 : n < TuGuiMoiNgay && cach > GuiCachNhau) BatDau(true);
        }

        static void BatDau(bool gui)
        {
            huy = new CancellationTokenSource(); viecLaGui = gui;
            viec = MayChu.Goi(gui ? So.DongGoi() : null, huy.Token);
            if (gui) Luu();
            TrangThai = gui ? "Đang gửi…" : "Đang tải…"; ThayDoi?.Invoke();
        }

        /// Nút Gửi ngay / Tải lại trong cửa sổ.
        public static void LamMoi(bool guiLuon)
        {
            if (viec != null) return;
            BatDau(guiLuon && So.CoViecGui && So.LanGuiHomNay(DateTime.Now) < GuiMoiNgay);
        }

        public static void Xong(string id) { So.DanhDauXong(id); choToi = DateTime.MinValue; Luu(); ThayDoi?.Invoke(); }
        public static void TamDung(bool b) { So.tamDung = b; Luu(); ThayDoi?.Invoke(); }

        static void NhanKetQua()
        {
            var r = viec.IsCanceled || viec.IsFaulted ? new KetQua { loi = "Chưa gửi được" } : viec.Result; viec = null;
            var nay = DateTime.Now;
            if (r.Duoc) { if (viecLaGui) So.GuiXong(r.tra, nay); else So.NhanXem(r.tra, nay); TrangThai = ""; }
            else
            {
                if (viecLaGui && r.ma == 400) So.BoGoiHong();
                TrangThai = r.loi; choToi = nay.AddMinutes(r.ma == 429 ? 60 : 5);
            }
            Luu(); ThayDoi?.Invoke();
        }

        static void LucThoat()
        {
            Luu();
            if (viec == null && So.CoViecGui && So.LanGuiHomNay(DateTime.Now) < GuiMoiNgay) BatDau(true);
            // chờ tối đa 4 giây; chưa xong thì lần mở Unity sau gửi lại đúng gói này
            if (viec != null && viec.Wait(4000)) NhanKetQua(); else huy?.Cancel();
        }

        // ---------- File trên máy (ngoài project, nên không lẫn vào Git của game) ----------
        static void Nap()
        {
            try { if (File.Exists(FileSo)) So = JsonUtility.FromJson<SoMay>(File.ReadAllText(FileSo)); }
            catch (Exception) { try { File.Copy(FileSo, FileSo + ".hong", true); } catch (IOException) { } }
            if (So == null) So = new SoMay();
            if (string.IsNullOrEmpty(So.may)) So.may = Guid.NewGuid().ToString("N").Substring(0, 12);
        }

        static void Luu()
        {
            canLuu = false; lanLuu = DateTime.Now;
            try
            {
                Directory.CreateDirectory(Path.GetDirectoryName(FileSo));
                File.WriteAllText(FileSo + ".tam", JsonUtility.ToJson(So));
                if (File.Exists(FileSo)) File.Replace(FileSo + ".tam", FileSo, null); else File.Move(FileSo + ".tam", FileSo);
            }
            catch (Exception e) when (e is IOException || e is UnauthorizedAccessException) { canLuu = true; }
        }
    }

    /// Số giây từ lần chạm chuột/phím gần nhất.
    static class MayTinh
    {
#if UNITY_EDITOR_WIN
        [System.Runtime.InteropServices.StructLayout(System.Runtime.InteropServices.LayoutKind.Sequential)] struct LASTINPUTINFO { public uint cbSize, dwTime; }
        [System.Runtime.InteropServices.DllImport("user32.dll")] static extern bool GetLastInputInfo(ref LASTINPUTINFO p);
        public static double GiayNghiTay()
        {
            var p = new LASTINPUTINFO { cbSize = 8 };
            return GetLastInputInfo(ref p) ? unchecked((uint)Environment.TickCount - p.dwTime) / 1000.0 : 0;
        }
#elif UNITY_EDITOR_OSX
        [System.Runtime.InteropServices.DllImport("/System/Library/Frameworks/ApplicationServices.framework/ApplicationServices")] static extern double CGEventSourceSecondsSinceLastEventType(int state, uint type);
        public static double GiayNghiTay() => CGEventSourceSecondsSinceLastEventType(0, uint.MaxValue);
#else
        public static double GiayNghiTay() => 0;
#endif
    }
}
