// Cửa sổ "Game của tôi": menu Dashboard > Việc game kế tiếp.
using System;
using System.Collections.Generic;
using System.Linq;
using UnityEditor;
using UnityEngine;

namespace LuyenCSharp
{
    public class CuaSoDashboard : EditorWindow
    {
        const string DaMo = "LuyenCSharp.daMo";
        Vector2 cuon; GUIStyle to, chu, nho;

        [MenuItem("Dashboard/Việc game kế tiếp")]
        static void Mo() { var w = GetWindow<CuaSoDashboard>("Game của tôi"); w.minSize = new Vector2(280, 240); w.Show(); }

        [MenuItem("Dashboard/Mở dashboard trên web")]
        static void MoWeb() => Application.OpenURL(MayChu.DiaChi + "/#u-game");

        [InitializeOnLoadMethod]
        static void LanDau() // vừa cài xong thì tự mở cửa sổ một lần
        {
            if (Application.isBatchMode || EditorPrefs.GetBool(DaMo)) return;
            EditorApplication.delayCall += () => { EditorPrefs.SetBool(DaMo, true); Mo(); };
        }

        void OnEnable() { TheoDoi.ThayDoi += Repaint; TaiNeuCu(); }
        void OnDisable() => TheoDoi.ThayDoi -= Repaint;
        void OnFocus() => TaiNeuCu();
        void OnInspectorUpdate() => Repaint(); // để số phút chạy theo

        static void TaiNeuCu()
        {
            if (TheoDoi.So != null && SoMay.Ms(DateTime.Now) - TheoDoi.So.lucXem > 30 * 60000L) TheoDoi.LamMoi(false);
        }

        void OnGUI()
        {
            var so = TheoDoi.So; if (so == null) return;
            if (to == null)
            {
                to = new GUIStyle(EditorStyles.boldLabel) { fontSize = 15, wordWrap = true };
                chu = new GUIStyle(EditorStyles.label) { wordWrap = true };
                nho = new GUIStyle(EditorStyles.miniLabel) { wordWrap = true };
            }
            cuon = EditorGUILayout.BeginScrollView(cuon);
            GUILayout.Space(6);
            var nay = DateTime.Now; var ds = so.xem.viec.Where(v => !so.DaTick(v.id)).ToList();
            if (so.lucXem == 0) GUILayout.Label(TheoDoi.DangGui ? "Đang tải việc từ dashboard…" : "Chưa tải được việc. Bấm Tải lại ở dưới.", chu);
            else if (ds.Count == 0) GUILayout.Label("Bấm Tải lại để xem việc tiếp theo.", chu);
            else VeViec(ds);

            GUILayout.Space(10);
            EditorGUILayout.LabelField("Làm game hôm nay", Phut(so.GiayNgayMoiMay(nay)) + (so.tamDung ? " (đang tạm dừng)" : ""), EditorStyles.boldLabel);
            EditorGUILayout.LabelField("7 ngày qua", Phut(Enumerable.Range(0, 7).Sum(i => so.GiayNgayMoiMay(nay.AddDays(-i)))));
            EditorGUILayout.LabelField("Việc đã xong", so.xem.xong + "/" + so.xem.tong);
            EditorGUILayout.LabelField("Lỗi trong Sổ lỗi", so.xem.loi + (so.LoiCho > 0 ? " · chờ gửi " + so.LoiCho : ""));

            GUILayout.Space(10);
            using (new EditorGUI.DisabledScope(TheoDoi.DangGui))
                if (GUILayout.Button(so.CoViecGui ? "Gửi ngay" : "Tải lại")) TheoDoi.LamMoi(true);
            var tam = EditorGUILayout.ToggleLeft("Tạm dừng tính giờ và ghi lỗi", so.tamDung);
            if (tam != so.tamDung) TheoDoi.TamDung(tam);
            GUILayout.Label(TheoDoi.TrangThai != "" ? TheoDoi.TrangThai : so.lucGui == 0 ? "Tự gửi khoảng 20 phút một lần và khi đóng Unity." :
                "Gửi lần cuối " + DateTimeOffset.FromUnixTimeMilliseconds(so.lucGui).LocalDateTime.ToString("HH:mm dd/MM") + ". Tự gửi khoảng 20 phút một lần và khi đóng Unity.", nho);
            EditorGUILayout.EndScrollView();
        }

        void VeViec(List<Viec> ds)
        {
            var v = ds[0];
            GUILayout.Label(v.daHoc ? "Việc kế tiếp" : "Việc kế tiếp (lớp chưa học tới)", nho);
            GUILayout.Label(v.ten, to);
            GUILayout.Label("Xong khi: " + v.xong, chu);
            GUILayout.Label(v.moc + Buoi(v), nho);
            using (new EditorGUILayout.HorizontalScope())
            {
                if (GUILayout.Button("Đã làm xong") && EditorUtility.DisplayDialog("Đánh dấu xong", v.ten + "\n\nXong khi: " + v.xong, "Đã đạt", "Chưa")) TheoDoi.Xong(v.id);
                if (GUILayout.Button("Xem trên web")) Application.OpenURL(MayChu.DiaChi + "/#u-game-" + v.id);
            }
            if (ds.Count < 2) return;
            GUILayout.Space(8); GUILayout.Label("Sau đó", nho);
            foreach (var x in ds.Skip(1)) GUILayout.Label("•  " + x.ten + (x.daHoc ? "" : Buoi(x)), chu);
        }

        static string Buoi(Viec v) => v.buoi == 0 ? "" : " · buổi " + v.buoi + (DateTime.TryParse(v.ngayBuoi, out var d) ? " (" + d.ToString("dd/MM") + ")" : "");
        static string Phut(int s) => s < 3600 ? s / 60 + " phút" : s / 3600 + " giờ " + s % 3600 / 60 + " phút";
    }
}
