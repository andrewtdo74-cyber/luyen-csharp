// Gọi dashboard qua mạng. Chạy ở luồng nền để Unity không bị khựng.
using System;
using System.Net.Http;
using System.Text;
using System.Threading;
using System.Threading.Tasks;
using UnityEngine;

namespace LuyenCSharp
{
    public class KetQua { public int ma; public TraVe tra; public string loi; public bool Duoc => ma == 200 && tra != null && tra.ok; }

    public static class MayChu
    {
        public static string DiaChi = "https://luyen-csharp.vercel.app";
        static readonly HttpClient http = new HttpClient { Timeout = TimeSpan.FromSeconds(20) };

        /// goi = null thì chỉ đọc. JSON được tạo ở luồng chính, trước khi sang luồng nền.
        public static Task<KetQua> Goi(Goi goi, CancellationToken huy)
        {
            var than = goi == null ? null : JsonUtility.ToJson(goi);
            return Task.Run(async () =>
            {
                try
                {
                    var url = DiaChi + "/api/unity";
                    using (var r = await (than == null ? http.GetAsync(url, huy) : http.PostAsync(url, new StringContent(than, Encoding.UTF8, "application/json"), huy)).ConfigureAwait(false))
                    {
                        var chu = await r.Content.ReadAsStringAsync().ConfigureAwait(false);
                        var kq = new KetQua { ma = (int)r.StatusCode };
                        try { kq.tra = JsonUtility.FromJson<TraVe>(chu); } catch (ArgumentException) { /* trang lỗi, không phải JSON */ }
                        if (!kq.Duoc) kq.loi = string.IsNullOrEmpty(kq.tra?.error) ? "Dashboard trả lỗi " + kq.ma : kq.tra.error;
                        return kq;
                    }
                }
                catch (Exception) { return new KetQua { loi = "Không nối được với dashboard, sẽ tự gửi lại sau" }; }
            });
        }
    }
}
