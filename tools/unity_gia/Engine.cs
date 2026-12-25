// Unity gia, du de CHAY code trong bai giang Unity ma khong can Unity that (dung boi tools/verify_unity_chay.py).
// Chi co nhung phan bai giang dung toi. Thu tu goi: Awake, OnEnable, Start, Update, coroutine, LateUpdate, Destroy cuoi khung hinh.
#pragma warning disable
using System; using System.Collections; using System.Collections.Generic; using System.Linq; using System.Reflection;

namespace UnityEngine
{
    public struct Vector2
    {
        public float x, y; public Vector2(float x, float y) { this.x = x; this.y = y; }
        public static Vector2 right => new Vector2(1, 0); public static Vector2 left => new Vector2(-1, 0); public static Vector2 up => new Vector2(0, 1); public static Vector2 zero => default;
        public float magnitude => MathF.Sqrt(x * x + y * y); public Vector2 normalized { get { float m = magnitude; return m > 1e-5f ? this / m : zero; } }
        public static Vector2 operator +(Vector2 a, Vector2 b) => new Vector2(a.x + b.x, a.y + b.y); public static Vector2 operator -(Vector2 a, Vector2 b) => new Vector2(a.x - b.x, a.y - b.y);
        public static Vector2 operator *(Vector2 a, float f) => new Vector2(a.x * f, a.y * f); public static Vector2 operator /(Vector2 a, float f) => new Vector2(a.x / f, a.y / f);
        public static float Distance(Vector2 a, Vector2 b) => (a - b).magnitude; public static implicit operator Vector3(Vector2 a) => new Vector3(a.x, a.y, 0); public static implicit operator Vector2(Vector3 a) => new Vector2(a.x, a.y);
        public override string ToString() => $"({x:F2}, {y:F2})";
    }
    public struct Vector3
    {
        public float x, y, z; public Vector3(float x, float y, float z = 0) { this.x = x; this.y = y; this.z = z; }
        public static Vector3 right => new Vector3(1, 0, 0); public static Vector3 left => new Vector3(-1, 0, 0); public static Vector3 up => new Vector3(0, 1, 0); public static Vector3 down => new Vector3(0, -1, 0);
        public static Vector3 forward => new Vector3(0, 0, 1); public static Vector3 back => new Vector3(0, 0, -1); public static Vector3 one => new Vector3(1, 1, 1); public static Vector3 zero => default;
        public float magnitude => MathF.Sqrt(x * x + y * y + z * z); public Vector3 normalized { get { float m = magnitude; return m > 1e-5f ? this / m : zero; } }
        public static Vector3 operator +(Vector3 a, Vector3 b) => new Vector3(a.x + b.x, a.y + b.y, a.z + b.z); public static Vector3 operator -(Vector3 a, Vector3 b) => new Vector3(a.x - b.x, a.y - b.y, a.z - b.z);
        public static Vector3 operator -(Vector3 a) => a * -1; public static Vector3 operator *(Vector3 a, float f) => new Vector3(a.x * f, a.y * f, a.z * f); public static Vector3 operator *(float f, Vector3 a) => a * f; public static Vector3 operator /(Vector3 a, float f) => new Vector3(a.x / f, a.y / f, a.z / f);
        public static float Distance(Vector3 a, Vector3 b) => (a - b).magnitude; public static float Dot(Vector3 a, Vector3 b) => a.x * b.x + a.y * b.y + a.z * b.z;
        public static Vector3 Lerp(Vector3 a, Vector3 b, float t) => a + (b - a) * Mathf.Clamp01(t);
        public static Vector3 MoveTowards(Vector3 a, Vector3 b, float d) { var v = b - a; float m = v.magnitude; return m <= d || m < 1e-6f ? b : a + v / m * d; }
        public override string ToString() => $"({x:F2}, {y:F2}, {z:F2})";
    }
    public struct Quaternion
    {
        public float x, y, z, w; public static Quaternion identity => new Quaternion { w = 1 };
        static float R(float d) => d * MathF.PI / 180f;
        public static Quaternion AngleAxis(float d, Vector3 a) { a = a.normalized; float s = MathF.Sin(R(d) / 2); return new Quaternion { x = a.x * s, y = a.y * s, z = a.z * s, w = MathF.Cos(R(d) / 2) }; }
        public static Quaternion Euler(float x, float y, float z) => AngleAxis(y, Vector3.up) * AngleAxis(x, Vector3.right) * AngleAxis(z, Vector3.forward);
        public static Quaternion operator *(Quaternion a, Quaternion b) => new Quaternion { w = a.w * b.w - a.x * b.x - a.y * b.y - a.z * b.z, x = a.w * b.x + a.x * b.w + a.y * b.z - a.z * b.y, y = a.w * b.y - a.x * b.z + a.y * b.w + a.z * b.x, z = a.w * b.z + a.x * b.y - a.y * b.x + a.z * b.w };
        public static Vector3 operator *(Quaternion q, Vector3 v) { var u = new Vector3(q.x, q.y, q.z); var t = Cross(u, v) * 2; return v + t * q.w + Cross(u, t); }
        static Vector3 Cross(Vector3 a, Vector3 b) => new Vector3(a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x);
        public static Quaternion LookRotation(Vector3 f) { f = f.normalized; float yaw = MathF.Atan2(f.x, f.z) * Mathf.Rad2Deg, pitch = -MathF.Asin(f.y) * Mathf.Rad2Deg; return Euler(pitch, yaw, 0); }
    }
    public struct Color
    {
        public float r, g, b, a; public Color(float r, float g, float b, float a = 1) { this.r = r; this.g = g; this.b = b; this.a = a; }
        public static Color white => new Color(1, 1, 1); public static Color red => new Color(1, 0, 0); public static Color yellow => new Color(1, .92f, .016f); public static Color gray => new Color(.5f, .5f, .5f); public static Color black => new Color(0, 0, 0); public static Color green => new Color(0, 1, 0); public static Color cyan => new Color(0, 1, 1);
        public static Color Lerp(Color x, Color y, float t) { t = Mathf.Clamp01(t); return new Color(x.r + (y.r - x.r) * t, x.g + (y.g - x.g) * t, x.b + (y.b - x.b) * t, x.a + (y.a - x.a) * t); }
        public static bool operator ==(Color a, Color b) => MathF.Abs(a.r - b.r) + MathF.Abs(a.g - b.g) + MathF.Abs(a.b - b.b) + MathF.Abs(a.a - b.a) < 1e-4f; public static bool operator !=(Color a, Color b) => !(a == b);
        public override string ToString() => $"RGBA({r:F2}, {g:F2}, {b:F2}, {a:F2})";
    }
    public struct Rect { public Rect(float x, float y, float w, float h) { } }
    public static class Mathf
    {
        public const float PI = MathF.PI, Rad2Deg = 180f / MathF.PI, Deg2Rad = MathF.PI / 180f;
        public static float Min(float a, float b) => MathF.Min(a, b); public static int Min(int a, int b) => Math.Min(a, b); public static float Max(float a, float b) => MathF.Max(a, b); public static int Max(int a, int b) => Math.Max(a, b);
        public static float Clamp(float v, float a, float b) => v < a ? a : v > b ? b : v; public static int Clamp(int v, int a, int b) => v < a ? a : v > b ? b : v; public static float Clamp01(float v) => Clamp(v, 0f, 1f);
        public static float Abs(float a) => MathF.Abs(a); public static int Abs(int a) => Math.Abs(a); public static float Sign(float a) => a >= 0 ? 1 : -1; public static float Sin(float a) => MathF.Sin(a); public static float Cos(float a) => MathF.Cos(a); public static float Sqrt(float a) => MathF.Sqrt(a); public static float Atan2(float y, float x) => MathF.Atan2(y, x);
        public static int CeilToInt(float a) => (int)MathF.Ceiling(a); public static int FloorToInt(float a) => (int)MathF.Floor(a); public static int RoundToInt(float a) => (int)MathF.Round(a);
        public static float Lerp(float a, float b, float t) => a + (b - a) * Clamp01(t); public static float MoveTowards(float a, float b, float d) => Abs(b - a) <= d ? b : a + Sign(b - a) * d; public static float PingPong(float t, float l) { t %= 2 * l; return l - Abs(t - l); }
    }
    public static class Random { static System.Random r = new System.Random(7); public static float value => (float)r.NextDouble(); public static float Range(float a, float b) => a + (b - a) * value; public static int Range(int a, int b) => a >= b ? a : r.Next(a, b); public static Vector2 insideUnitCircle { get { float a = Range(0f, 6.2831f), m = MathF.Sqrt(value); return new Vector2(m * MathF.Cos(a), m * MathF.Sin(a)); } } }
    public static class Time { public static float deltaTime, time, timeScale = 1f, unscaledDeltaTime, fixedDeltaTime = .02f; public static int frameCount; }
    public static class Debug { public static void Log(object o) => May.Ghi(o); public static void LogWarning(object o) => May.Ghi("[vang] " + o); public static void LogError(object o) => May.Ghi("[do] " + o); }
    public static class Gizmos { public static Color color; public static int soDoan; public static void DrawLine(Vector3 a, Vector3 b) => soDoan++; public static void DrawWireCube(Vector3 a, Vector3 b) => soDoan++; public static void DrawWireSphere(Vector3 a, float r) => soDoan++; }
    public static class GUI { public static string nhan = ""; public static void Label(Rect r, string s) => nhan = s; }
    public static class Screen { public static int width = 1920, height = 1080; }

    public class Object
    {
        string _ten = ""; public bool daXoa; public virtual string name { get => _ten; set => _ten = value; }
        static bool Trong(Object o) => o is null || o.daXoa;
        public static bool operator ==(Object a, Object b) => Trong(a) && Trong(b) || ReferenceEquals(a, b); public static bool operator !=(Object a, Object b) => !(a == b);
        public static implicit operator bool(Object o) => !Trong(o); public override bool Equals(object o) => ReferenceEquals(this, o); public override int GetHashCode() => System.Runtime.CompilerServices.RuntimeHelpers.GetHashCode(this);
        public static void Destroy(Object o, float t = 0) => May.choXoa.Add((o, Time.time + t));
        public static T Instantiate<T>(T mau) where T : Object => Instantiate(mau, mau is GameObject g ? g.transform.position : ((Component)(object)mau).transform.position, Quaternion.identity);
        public static T Instantiate<T>(T mau, Vector3 p, Quaternion q) where T : Object
        {
            var g = mau as GameObject ?? ((Component)(object)mau).gameObject; var moi = g.Chep(null); moi.transform.position = p; moi.transform.rotation = q; moi.name = g.name + "(Clone)"; moi.laMau = false; moi.BatDau();
            return mau is GameObject ? (T)(object)moi : (T)(object)moi.comps.First(c => c.GetType() == mau.GetType());
        }
    }
    public class Component : Object
    {
        public GameObject gameObject; public Transform transform => gameObject.transform; public override string name { get => gameObject.name; set => gameObject.name = value; }
        public T GetComponent<T>() => gameObject.GetComponent<T>(); public T GetComponentInChildren<T>() => gameObject.GetComponentInChildren<T>(); public T GetComponentInParent<T>() { for (var t = transform; t is not null; t = t.parent) { var c = t.GetComponent<T>(); if (c is not null) return c; } return default; }
        public bool CompareTag(string s) => gameObject.tag == s;
    }
    public class Behaviour : Component { bool bat = true; public bool enabled { get => bat; set { if (bat == value) return; bat = value; gameObject.CapNhat(); } } public bool isActiveAndEnabled => bat && gameObject.activeInHierarchy; }
    public class Transform : Component, IEnumerable
    {
        public Transform parent; public List<Transform> con = new List<Transform>(); public Vector3 localPosition, localScale = Vector3.one; public Quaternion localRotation = Quaternion.identity;
        static Vector3 Nhan(Vector3 a, Vector3 b) => new Vector3(a.x * b.x, a.y * b.y, a.z * b.z);
        public Vector3 lossyScale => parent is null ? localScale : Nhan(parent.lossyScale, localScale);
        public Vector3 position { get => parent is null ? localPosition : parent.position + parent.rotation * Nhan(parent.lossyScale, localPosition); set { if (parent is null) localPosition = value; else { var s = parent.lossyScale; var d = parent.rotation; var q = new Quaternion { x = -d.x, y = -d.y, z = -d.z, w = d.w } * (value - parent.position); localPosition = new Vector3(q.x / s.x, q.y / s.y, q.z / s.z); } } }
        public Quaternion rotation { get => parent is null ? localRotation : parent.rotation * localRotation; set { if (parent is null) localRotation = value; else { var d = parent.rotation; localRotation = new Quaternion { x = -d.x, y = -d.y, z = -d.z, w = d.w } * value; } } }
        public Vector3 right { get => rotation * Vector3.right; } public Vector3 up => rotation * Vector3.up; public Vector3 forward { get => rotation * Vector3.forward; set => rotation = Quaternion.LookRotation(value); }
        public void Rotate(float x, float y, float z) => localRotation = localRotation * Quaternion.Euler(x, y, z); public void Translate(Vector3 v) => position += rotation * v; public void LookAt(Transform t) => LookAt(t.position); public void LookAt(Vector3 p) => rotation = Quaternion.LookRotation(p - position);
        public void SetParent(Transform p) { parent?.con.Remove(this); parent = p; p?.con.Add(this); } public int childCount => con.Count; public Transform GetChild(int i) => con[i]; public IEnumerator GetEnumerator() => con.GetEnumerator();
    }
    public class Sprite : Object { }
    public class SpriteRenderer : Component { public Sprite sprite; public Color color = Color.white; public bool flipX; public int sortingOrder; public string sortingLayerName; public bool enabled = true; }
    public class Renderer : Component { public Material material = new Material(); public bool enabled = true; }
    public class MeshRenderer : Renderer { }
    public class Material : Object { public Color color = Color.white; }
    public class Light : Behaviour { public float intensity = 1; public Color color = Color.white; }
    public class Camera : Behaviour { public static Camera main; public float orthographicSize = 5, fieldOfView = 60, aspect = 16f / 9f; public bool orthographic = true;
        public Vector3 ScreenToWorldPoint(Vector3 p) => transform.position + new Vector3((p.x / Screen.width * 2 - 1) * orthographicSize * aspect, (p.y / Screen.height * 2 - 1) * orthographicSize, p.z); }
    public enum PrimitiveType { Cube, Sphere, Capsule, Cylinder, Plane, Quad }

    public class GameObject : Object
    {
        public Transform transform; public List<Component> comps = new List<Component>(); public string tag = "Untagged"; bool bat = true; public bool laMau;
        public GameObject(string n = "GameObject") { name = n; transform = new Transform { gameObject = this }; comps.Add(transform); May.vat.Add(this); }
        public static GameObject CreatePrimitive(PrimitiveType t) { var g = new GameObject(t.ToString()); g.AddComponent<MeshRenderer>(); return g; }
        public bool activeSelf => bat; public bool activeInHierarchy { get { for (var t = transform; t is not null; t = t.parent) if (!t.gameObject.bat || t.gameObject.laMau) return false; return true; } }
        public void SetActive(bool b) { bat = b; CapNhat(); }
        public T AddComponent<T>() where T : Component, new() { var c = new T { gameObject = this }; comps.Add(c); return c; }
        public T GetComponent<T>() => (T)(object)comps.FirstOrDefault(c => c is T && !c.daXoa); public T GetComponentInChildren<T>() { var c = GetComponent<T>(); if (c is not null) return c; foreach (var x in transform.con) { c = x.gameObject.GetComponentInChildren<T>(); if (c is not null) return c; } return default; }
        public void CapNhat() { foreach (var m in comps.OfType<MonoBehaviour>().ToArray()) m.DongBo(); foreach (var c in transform.con.ToArray()) c.gameObject.CapNhat(); }
        public void BatDau() => CapNhat();
        public GameObject Chep(Transform cha)
        {   // chep vat va vat con; o tham chieu toi chinh no hoac vat con duoc doi sang ban chep
            var map = new Dictionary<object, object>(); var g = ChepCay(cha, map);
            foreach (var kv in map) if (kv.Value is MonoBehaviour m) foreach (var f in m.GetType().GetFields(BindingFlags.Instance | BindingFlags.Public)) if (f.GetValue(m) is object o && map.TryGetValue(o, out var n)) f.SetValue(m, n);
            return g;
        }
        GameObject ChepCay(Transform cha, Dictionary<object, object> map)
        {
            var g = new GameObject(name) { bat = bat, tag = tag, laMau = true }; map[this] = g; map[transform] = g.transform; g.transform.localPosition = transform.localPosition; g.transform.localScale = transform.localScale; g.transform.localRotation = transform.localRotation; if (cha is not null) g.transform.SetParent(cha);
            foreach (var c in comps.Skip(1))
            {
                var n = (Component)Activator.CreateInstance(c.GetType()); n.gameObject = g; g.comps.Add(n); map[c] = n;
                foreach (var f in c.GetType().GetFields(BindingFlags.Instance | BindingFlags.Public | BindingFlags.FlattenHierarchy).Where(f => f.DeclaringType != typeof(Object) && f.DeclaringType != typeof(Component) && f.DeclaringType != typeof(MonoBehaviour))) f.SetValue(n, f.GetValue(c));
                for (var t = c.GetType(); t != typeof(MonoBehaviour) && t != typeof(Component) && t != null; t = t.BaseType) foreach (var f in t.GetFields(BindingFlags.Instance | BindingFlags.NonPublic | BindingFlags.DeclaredOnly).Where(f => f.IsDefined(typeof(SerializeField)))) f.SetValue(n, f.GetValue(c));
                if (c is Behaviour b && !b.enabled) ((Behaviour)n).enabled = false;
            }
            foreach (var c in transform.con) { var k = c.gameObject.ChepCay(g.transform, map); k.laMau = false; }
            return g;
        }
    }

    public class YieldInstruction { } public class WaitForSeconds : YieldInstruction { public float s; public WaitForSeconds(float s) => this.s = s; } public class WaitForEndOfFrame : YieldInstruction { }
    public class WaitUntil : YieldInstruction { public Func<bool> f; public WaitUntil(Func<bool> f) => this.f = f; }
    public class Coroutine : YieldInstruction { public Stack<IEnumerator> nx = new Stack<IEnumerator>(); public float toi; public Func<bool> cho; public Coroutine doi; public bool xong; }
    public class MonoBehaviour : Behaviour
    {
        bool daAwake, daStart, dangBat; List<Coroutine> co = new List<Coroutine>();
        public void Goi(string n) { for (var t = GetType(); t != typeof(MonoBehaviour); t = t.BaseType) { var m = t.GetMethod(n, BindingFlags.Instance | BindingFlags.Public | BindingFlags.NonPublic | BindingFlags.DeclaredOnly, null, Type.EmptyTypes, null); if (m == null) continue; try { if (m.Invoke(this, null) is IEnumerator e) StartCoroutine(e); } catch (TargetInvocationException e) { May.Ghi($"[loi] {e.InnerException.GetType().Name} {GetType().Name}.{n}: {e.InnerException.Message}"); } return; } }
        public void DongBo()
        {
            if (daXoa) return; bool act = gameObject.activeInHierarchy;
            if (act && !daAwake) { daAwake = true; Goi("Awake"); }
            bool nay = act && enabled; if (nay != dangBat) { dangBat = nay; Goi(nay ? "OnEnable" : "OnDisable"); } if (!act) co.Clear();
        }
        public void BuocStart() { if (dangBat && !daStart && !daXoa) { daStart = true; Goi("Start"); } }
        public void Buoc(string n) { if (dangBat && daStart && !daXoa) Goi(n); }
        public Coroutine StartCoroutine(IEnumerator e) { if (!gameObject.activeInHierarchy) { May.Ghi($"[do] Coroutine couldn't be started because the the game object '{name}' is inactive!"); return null; } var c = new Coroutine(); c.nx.Push(e); co.Add(c); Tien(c); return c; }
        public void StopAllCoroutines() => co.Clear(); public void StopCoroutine(Coroutine c) => co.Remove(c);
        void Tien(Coroutine c)
        {
            c.cho = null; c.doi = null; c.toi = 0;
            while (c.nx.Count > 0)
            {
                var e = c.nx.Peek(); bool con; try { con = e.MoveNext(); } catch (Exception x) { May.Ghi($"[loi] {x.GetType().Name} coroutine {GetType().Name}: {x.Message}"); con = false; c.nx.Clear(); break; }
                if (!con) { c.nx.Pop(); continue; }
                if (e.Current is WaitForSeconds w) c.toi = Time.time + w.s; else if (e.Current is WaitUntil u) c.cho = u.f; else if (e.Current is Coroutine k) c.doi = k; else if (e.Current is IEnumerator i) { c.nx.Push(i); continue; }
                return;
            }
            c.xong = true; co.Remove(c);
        }
        public void BuocCo() { foreach (var c in co.ToArray()) if (co.Contains(c) && Time.time >= c.toi && (c.cho == null || c.cho()) && (c.doi == null || c.doi.xong)) Tien(c); }
        public void Invoke(string n, float s) { IEnumerator G() { yield return new WaitForSeconds(s); Goi(n); } StartCoroutine(G()); }
        public void DaBiXoa() { DongBoTat(); Goi("OnDestroy"); daXoa = true; co.Clear(); } void DongBoTat() { if (dangBat) { dangBat = false; Goi("OnDisable"); } }
    }
    [AttributeUsage(AttributeTargets.All)] public class SerializeField : Attribute { }
    public class HeaderAttribute : Attribute { public HeaderAttribute(string s) { } } public class RangeAttribute : Attribute { public RangeAttribute(float a, float b) { } } public class TooltipAttribute : Attribute { public TooltipAttribute(string s) { } } public class MinAttribute : Attribute { public MinAttribute(float a) { } }
    public class DefaultExecutionOrder : Attribute { public int so; public DefaultExecutionOrder(int so) => this.so = so; } public class RequireComponent : Attribute { public RequireComponent(Type t) { } } public class ContextMenu : Attribute { public ContextMenu(string s) { } }

    /// <summary>Dieu khien Unity gia: chay tung khung hinh, bam phim, doc Console.</summary>
    public static class May
    {
        public static List<GameObject> vat = new List<GameObject>(); public static List<(Object o, float t)> choXoa = new List<(Object, float)>(); public static List<string> log = new List<string>();
        public static float buoc = 1f / 64f; // chia het trong nhi phan de so tron
        public static void Ghi(object o) => log.Add(o?.ToString() ?? "Null");
        static IEnumerable<MonoBehaviour> Script => vat.ToArray().SelectMany(g => g.comps.OfType<MonoBehaviour>().ToArray()).OrderBy(m => m.GetType().GetCustomAttribute<DefaultExecutionOrder>()?.so ?? 0);
        public static void Khung()
        {
            foreach (var g in vat.ToArray()) if (g.transform.parent is null) g.CapNhat();
            foreach (var s in Script.ToArray()) s.BuocStart();
            Time.unscaledDeltaTime = buoc; Time.deltaTime = buoc * Time.timeScale; Time.time += Time.deltaTime; Time.frameCount++;
            foreach (var s in Script.ToArray()) s.Buoc("Update"); foreach (var s in Script.ToArray()) s.BuocCo(); foreach (var s in Script.ToArray()) s.Buoc("LateUpdate"); foreach (var s in Script.ToArray()) s.Buoc("OnGUI");
            foreach (var x in choXoa.Where(x => x.t <= Time.time).ToArray()) { choXoa.Remove(x); Xoa(x.o); }
            InputSystem.Phim.CuoiKhung();
        }
        static void Xoa(Object o) { if (o is null || o.daXoa) return; if (o is GameObject g) { foreach (var c in g.transform.con.ToArray()) Xoa(c.gameObject); foreach (var c in g.comps.ToArray()) if (c is MonoBehaviour m) m.DaBiXoa(); else c.daXoa = true; g.daXoa = true; g.transform.parent?.con.Remove(g.transform); vat.Remove(g); } else { if (o is MonoBehaviour m) m.DaBiXoa(); o.daXoa = true; ((Component)o).gameObject.comps.Remove((Component)o); } }
        public static void Chay(float giay) { int n = (int)MathF.Round(giay / buoc); for (int i = 0; i < n; i++) Khung(); }
        public static void Bam(string p, int lan = 1) { for (int i = 0; i < lan; i++) { InputSystem.Phim.Nhan(p); Khung(); InputSystem.Phim.Nha(p); Khung(); } }
        public static void Giu(string p, float giay) { InputSystem.Phim.Nhan(p); Chay(giay); InputSystem.Phim.Nha(p); }
        public static GameObject Vat(string n, float x = 0, float y = 0, Transform cha = null) { var g = new GameObject(n); if (cha is not null) g.transform.SetParent(cha); g.transform.localPosition = new Vector3(x, y, 0); return g; }
        public static void Moi() { vat.Clear(); choXoa.Clear(); log.Clear(); Time.time = 0; Time.timeScale = 1; InputSystem.Phim.Moi(); }
    }
}
namespace UnityEngine.InputSystem
{
    public class ButtonControl { public string p; public ButtonControl(string p) => this.p = p; public bool isPressed => Phim.giu.Contains(p); public bool wasPressedThisFrame => Phim.xuong.Contains(p); public bool wasReleasedThisFrame => Phim.nha.Contains(p); }
    public class Doc2 { public Vector2 ReadValue() => Mouse.viTri; }
    public static class Phim { public static HashSet<string> giu = new(), xuong = new(), nha = new(); public static void Nhan(string p) { if (giu.Add(p)) xuong.Add(p); } public static void Nha(string p) { if (giu.Remove(p)) nha.Add(p); } public static void CuoiKhung() { xuong.Clear(); nha.Clear(); } public static void Moi() { giu.Clear(); CuoiKhung(); } }
    public class Mouse { public static Mouse current = new Mouse(); public static Vector2 viTri; public ButtonControl leftButton = new("chuot"), rightButton = new("chuotphai"); public Doc2 position = new Doc2(); }
    public partial class Keyboard { public static Keyboard current = new Keyboard(); }
}
namespace UnityEngine.Rendering.Universal { public class Light2D : UnityEngine.Behaviour { public float intensity = 1; public UnityEngine.Color color = UnityEngine.Color.white; } }
namespace UnityEngine.SceneManagement { public struct Scene { public int buildIndex; public string name; } public static class SceneManager { public static int soLanTai; public static Scene GetActiveScene() => default; public static void LoadScene(int i) => soLanTai++; public static void LoadScene(string s) => soLanTai++; } }
