// Chay code C# that va ghi lai tung buoc (dong nao chay, bien chua gi, in ra gi).
// stdin: JSON [{ "code": "...", "inp": ["dong nhap 1", ...] }]   stdout: JSON [{ "nodes": {...}, "ev": [...], "err": "..." }]
// Cach lam: Roslyn doc code, chen loi goi T.* quanh moi lenh, bien dich trong bo nho roi chay.
using System.Collections;
using System.Globalization;
using System.Reflection;
using System.Text;
using System.Text.Encodings.Web;
using System.Text.Json;
using Microsoft.CodeAnalysis;
using Microsoft.CodeAnalysis.CSharp;
using Microsoft.CodeAnalysis.CSharp.Syntax;

public record Job(string code, string[] inp);

/// Cac ham duoc chen vao code cua bai hoc
public static class T
{
    public const int Max = 400;
    public class Stop : Exception { }
    public static List<object> Ev; public static StringWriter Out; public static int Cur; static int seen; static List<string> holes = new();
    public static void Reset() { Ev = new(); Out = new StringWriter { NewLine = "\n" }; Cur = 0; seen = 0; holes = new(); }

    public static string Fmt(object v) => v switch
    {
        null => "null",
        string s => "\"" + s.Replace("\\", "\\\\").Replace("\"", "\\\"").Replace("\n", "\\n").Replace("\t", "\\t") + "\"",
        char c => $"'{c}'",
        bool b => b ? "true" : "false",
        IFormattable f => f.ToString(null, CultureInfo.InvariantCulture),
        IEnumerable e => "[" + string.Join(", ", e.Cast<object>().Select(Fmt)) + "]",
        _ => v.ToString()
    };
    public static void Add(string t, int id, (string, object)[] vars, string r = null)
    {
        if (Ev.Count >= Max) throw new Stop();
        var all = Out.ToString(); var d = all[seen..]; seen = all.Length;
        Ev.Add(new { t, id, vars = vars?.Select(v => new[] { v.Item1, Fmt(v.Item2) }), o = d, r, h = holes });
        holes = new();
    }
    public static void P(int id) => Cur = id;
    public static void L(int id) => Add("L", id, null);
    public static void A(int id, params (string, object)[] vars) => Add("A", id, vars);
    public static bool C(int id, bool r, params (string, object)[] vars) { Add("C", id, vars, r ? "1" : "0"); return r; }
    public static X V<X>(int id, X v, params (string, object)[] vars) { Add("A", id, vars, Fmt(v)); return v; }
    public static X H<X>(X v) { holes.Add(Fmt(v)); return v; }
}

public class Keyboard : TextReader
{
    readonly Queue<string> q; public Keyboard(string[] a) => q = new(a ?? Array.Empty<string>());
    public override string ReadLine()
    {
        T.Add("W", T.Cur, null);
        if (q.Count == 0) throw new InvalidOperationException("thieu dong @@IN:");
        var s = q.Dequeue(); T.Out.Write("\u0001" + s + "\u0002\n"); return s;
    }
}

class Gen
{
    readonly SemanticModel m; readonly SyntaxTree tree; public readonly Dictionary<int, object> Nodes = new(); int next = 1;
    public Gen(SemanticModel m, SyntaxTree t) { this.m = m; tree = t; }

    int Node(SyntaxNode at, string k, object info = null) => NodeSpan(at.SpanStart, at.Span.End, at, k, info);
    int NodeSpan(int a, int b, SyntaxNode at, string k, object info)
    {
        var s = tree.GetLineSpan(Microsoft.CodeAnalysis.Text.TextSpan.FromBounds(a, b));
        Nodes[next] = new
        {
            k, l0 = s.StartLinePosition.Line, c0 = s.StartLinePosition.Character, l1 = s.EndLinePosition.Line, c1 = s.EndLinePosition.Character,
            loops = at.AncestorsAndSelf().Where(IsLoop).Select(x => x.SpanStart).Reverse(), info
        };
        return next++;
    }
    static bool IsLoop(SyntaxNode n) => n is ForStatementSyntax or WhileStatementSyntax or DoStatementSyntax or ForEachStatementSyntax;

    object Expr(ExpressionSyntax e)
    {
        if (e == null) return null;
        var ids = e.DescendantNodesAndSelf().OfType<IdentifierNameSyntax>().Where(i => m.GetSymbolInfo(i).Symbol is ILocalSymbol)
            .Select(i => new object[] { i.SpanStart - e.SpanStart, i.Identifier.Text }).ToList();
        var holes = e is InterpolatedStringExpressionSyntax s ? s.Contents.OfType<InterpolationSyntax>().Select(i => new { src = i.ToString(), e = Expr(i.Expression) }).ToList() : null;
        var k = e is LiteralExpressionSyntax || e is PrefixUnaryExpressionSyntax { Operand: LiteralExpressionSyntax } ? "lit" : e is IdentifierNameSyntax ? "id" : holes != null ? "mau" : "tinh";
        return new { s = e.ToString(), k, ids, holes, t = TypeName(m.GetTypeInfo(e).Type) };
    }
    static string TypeName(ITypeSymbol t) => t?.ToDisplayString(SymbolDisplayFormat.MinimallyQualifiedFormat);

    /// cac bien dang song va da co gia tri ngay sau nut n
    string Vars(SyntaxNode n, bool entry = false, int? pos = null)
    {
        var df = n is StatementSyntax st ? m.AnalyzeDataFlow(st) : m.AnalyzeDataFlow((ExpressionSyntax)n);
        var ok = entry ? df.DefinitelyAssignedOnEntry : df.DefinitelyAssignedOnExit;
        int at = pos ?? n.Span.End;
        var v = m.LookupSymbols(n.SpanStart).OfType<ILocalSymbol>()
            .Where(s => s.Locations[0].SourceSpan.Start < at && (s.IsConst || ok.Contains(s, SymbolEqualityComparer.Default)))
            .OrderBy(s => s.Locations[0].SourceSpan.Start).Select(s => $"(\"{s.Name}\", (object){s.Name})");
        return string.Concat(v.Select(x => ", " + x));
    }

    /// chep lai code, boc cac o { } cua chuoi $ bang T.H de biet gia tri dien vao
    class HoleRewriter : CSharpSyntaxRewriter
    {
        public override SyntaxNode VisitInterpolation(InterpolationSyntax n)
        {
            if (n.Ancestors().OfType<InterpolationSyntax>().Any()) return n;
            return n.WithExpression(SyntaxFactory.ParseExpression($"T.H({n.Expression})"));
        }
    }
    static string Txt(SyntaxNode n)
    {
        var top = n.DescendantNodesAndSelf().OfType<InterpolatedStringExpressionSyntax>().FirstOrDefault();
        bool simple = n is ExpressionStatementSyntax { Expression: InvocationExpressionSyntax c } && c.ArgumentList.Arguments.FirstOrDefault()?.Expression == top
            || n is LocalDeclarationStatementSyntax || n is ExpressionStatementSyntax { Expression: AssignmentExpressionSyntax };
        return top != null && simple ? new HoleRewriter().Visit(n).ToString() : n.ToString();
    }

    object DeclInfo(VariableDeclarationSyntax d, bool isConst = false) => new
    {
        isConst, isVar = d.Type.IsVar,
        items = d.Variables.Select(v => new { n = v.Identifier.Text, t = TypeName(((ILocalSymbol)m.GetDeclaredSymbol(v)).Type), e = Expr(v.Initializer?.Value) })
    };
    (string, object) ExprInfo(ExpressionSyntax e)
    {
        switch (e)
        {
            case AssignmentExpressionSyntax a: return ("gan", new { n = a.Left.ToString(), op = a.OperatorToken.Text, e = Expr(a.Right) });
            case PostfixUnaryExpressionSyntax p: return ("tang", new { n = p.Operand.ToString(), op = p.OperatorToken.Text });
            case PrefixUnaryExpressionSyntax p: return ("tang", new { n = p.Operand.ToString(), op = p.OperatorToken.Text });
            case InvocationExpressionSyntax c when c.Expression.ToString() is "Console.WriteLine" or "Console.Write":
                return ("in", new { ln = c.Expression.ToString().EndsWith("Line"), e = Expr(c.ArgumentList.Arguments.FirstOrDefault()?.Expression) });
            default: return ("khac", new { e = Expr(e) });
        }
    }

    public string Seq(IEnumerable<StatementSyntax> l) => string.Join("\n", l.Select(S));
    string Body(StatementSyntax s) => "{ " + S(s) + " }";

    public string S(StatementSyntax st)
    {
        switch (st)
        {
            case BlockSyntax b: return "{ " + Seq(b.Statements) + " }";
            case LocalDeclarationStatementSyntax d: { int id = Node(d, "tao", DeclInfo(d.Declaration, d.IsConst)); return $"T.P({id}); {Txt(d)} T.A({id}{Vars(d)});"; }
            case ExpressionStatementSyntax x: { var (k, i) = ExprInfo(x.Expression); int id = Node(x, k, i); return $"T.P({id}); {Txt(x)} T.A({id}{Vars(x)});"; }
            case IfStatementSyntax f:
                {
                    string el = f.Else == null ? "" : f.Else.Statement is IfStatementSyntax ? "if" : "else";
                    int id = Node(f.Condition, "dk", new { of = "if", e = Expr(f.Condition), el, lenh = f.Statement is BlockSyntax ? null : f.Statement.ToString() });
                    return $"T.P({id}); if (T.C({id}, {f.Condition}{Vars(f.Condition)})) {Body(f.Statement)}" + (f.Else == null ? "" : " else " + Body(f.Else.Statement));
                }
            case WhileStatementSyntax w:
                { int id = Node(w.Condition, "dk", new { of = "while", e = Expr(w.Condition) }); return $"T.L({id}); while (T.C({id}, {w.Condition}{Vars(w.Condition)})) {Body(w.Statement)}"; }
            case DoStatementSyntax w:
                { int id = Node(w.Condition, "dk", new { of = "do", e = Expr(w.Condition) }); return $"T.L({id}); do {Body(w.Statement)} while (T.C({id}, {w.Condition}{Vars(w.Condition)}));"; }
            case ForStatementSyntax f:
                {
                    var sb = new StringBuilder("{ "); int idc = Node(f.Condition, "dk", new { of = "for", e = Expr(f.Condition), dem = f.Declaration?.Variables.Select(v => v.Identifier.Text) });
                    sb.Append($"T.L({idc}); ");
                    if (f.Declaration != null)
                    {
                        int id = Node(f.Declaration, "tao", DeclInfo(f.Declaration));
                        sb.Append($"{f.Declaration}; T.A({id}{Vars(f.Condition, true)}); ");
                    }
                    foreach (var i in f.Initializers) { var (k, inf) = ExprInfo(i); sb.Append($"{i}; T.A({Node(i, k, inf)}{Vars(i)}); "); }
                    var inc = f.Incrementors.Select(i => { var (k, inf) = ExprInfo(i); return $"{i}, T.A({Node(i, k, inf)}{Vars(i, false, f.Statement.SpanStart)})"; });
                    sb.Append($"for (; T.C({idc}, {f.Condition}{Vars(f.Condition)}); {string.Join(", ", inc)}) {Body(f.Statement)} }}");
                    return sb.ToString();
                }
            case ForEachStatementSyntax f:
                {
                    var inf = new { n = f.Identifier.Text, t = TypeName(m.GetDeclaredSymbol(f).Type), e = Expr(f.Expression) };
                    int id = NodeSpan(f.SpanStart, f.CloseParenToken.Span.End, f, "moi", inf), id2 = NodeSpan(f.SpanStart, f.CloseParenToken.Span.End, f, "moihet", inf);
                    return $"T.L({id}); foreach ({f.Type} {f.Identifier} in {f.Expression}) {{ T.A({id}{Vars(f.Expression)}, (\"{f.Identifier}\", (object){f.Identifier})); {S(f.Statement)} }} T.A({id2}{Vars(f.Expression)});";
                }
            case SwitchStatementSyntax w:
                {
                    int id = NodeSpan(w.SwitchKeyword.SpanStart, w.CloseParenToken.Span.End, w, "switch", new { e = Expr(w.Expression) });
                    var sb = new StringBuilder($"T.P({id}); switch (T.V({id}, {w.Expression}{Vars(w.Expression)})) {{ ");
                    foreach (var sec in w.Sections)
                    {
                        var labs = sec.Labels.Select(l => { var p = tree.GetLineSpan(l.Span); return new { s = l is CaseSwitchLabelSyntax c ? c.Value.ToString() : l is DefaultSwitchLabelSyntax ? null : l.ToString(), l = p.StartLinePosition.Line, c0 = p.StartLinePosition.Character, c1 = p.EndLinePosition.Character }; });
                        int ids = Node(sec.Labels[0], "case", new { labs, e = Expr(w.Expression) });
                        sb.Append(string.Join(" ", sec.Labels)).Append($" T.A({ids}{Vars(sec.Statements[0], true, sec.Statements[0].SpanStart)}); ").Append(Seq(sec.Statements));
                    }
                    return sb.Append(" }").ToString();
                }
            case BreakStatementSyntax b:
                { var o = b.Ancestors().First(x => IsLoop(x) || x is SwitchStatementSyntax); int id = Node(b, "break", new { of = o is SwitchStatementSyntax ? "switch" : "loop" }); return $"T.A({id}{Vars(b, true)}); break;"; }
            case ContinueStatementSyntax c: { int id = Node(c, "continue"); return $"T.A({id}{Vars(c, true)}); continue;"; }
            default: throw new Exception($"chua ho tro lenh: {st.Kind()}");
        }
    }
}

static class Program
{
    static readonly CSharpParseOptions Opt = new(LanguageVersion.Latest);
    const string Usings = "global using System; global using System.Collections.Generic; global using System.Linq;";
    static readonly MetadataReference[] Refs = ((string)AppContext.GetData("TRUSTED_PLATFORM_ASSEMBLIES")).Split(Path.PathSeparator)
        .Append(typeof(T).Assembly.Location).Distinct().Select(p => (MetadataReference)MetadataReference.CreateFromFile(p)).ToArray();

    static CSharpCompilation Comp(SyntaxTree t) => CSharpCompilation.Create("bai" + Guid.NewGuid().ToString("N"), new[] { t, CSharpSyntaxTree.ParseText(Usings, Opt) }, Refs,
        new CSharpCompilationOptions(OutputKind.ConsoleApplication));
    static string Errs(IEnumerable<Diagnostic> d) => string.Join("; ", d.Where(x => x.Severity == DiagnosticSeverity.Error).Select(x => x.ToString()));

    static object Run(Job j)
    {
        var tree = CSharpSyntaxTree.ParseText(j.code, Opt); var comp = Comp(tree);
        var e = Errs(comp.GetDiagnostics()); if (e != "") return new { err = "khong bien dich duoc: " + e };
        var gen = new Gen(comp.GetSemanticModel(tree), tree);
        var src = gen.Seq(tree.GetCompilationUnitRoot().Members.Cast<GlobalStatementSyntax>().Select(g => g.Statement));
        var ms = new MemoryStream(); var r = Comp(CSharpSyntaxTree.ParseText(src, Opt)).Emit(ms);
        if (!r.Success) return new { err = "loi cong cu: " + Errs(r.Diagnostics) + "\n" + src };
        T.Reset(); Console.SetOut(T.Out); Console.SetIn(new Keyboard(j.inp)); string err = null;
        try { var ep = Assembly.Load(ms.ToArray()).EntryPoint; ep.Invoke(null, ep.GetParameters().Length == 0 ? null : new object[] { Array.Empty<string>() }); }
        catch (TargetInvocationException x) when (x.InnerException is T.Stop) { err = $"qua {T.Max} buoc"; }
        catch (TargetInvocationException x) { T.Add("X", T.Cur, null, $"{x.InnerException.GetType().Name}: {x.InnerException.Message}"); }
        var ev = T.Ev; var full = T.Out.ToString();
        if (err == null) // chay lai code goc, khong chen gi: phai in ra y het
        {
            var m2 = new MemoryStream(); comp.Emit(m2); T.Reset(); Console.SetOut(T.Out); Console.SetIn(new Keyboard(j.inp));
            try { var ep = Assembly.Load(m2.ToArray()).EntryPoint; ep.Invoke(null, ep.GetParameters().Length == 0 ? null : new object[] { Array.Empty<string>() }); }
            catch (TargetInvocationException) { }
            if (T.Out.ToString() != full) err = $"in ra khac code goc: '{full}' / '{T.Out}'";
        }
        return new { nodes = gen.Nodes, ev, err, full };
    }

    static void Main()
    {
        CultureInfo.DefaultThreadCurrentCulture = CultureInfo.CurrentCulture = new CultureInfo("vi-VN"); // so le in dau phay nhu may Windows tieng Viet
        var real = new StreamWriter(Console.OpenStandardOutput(), new UTF8Encoding(false));
        var jobs = JsonSerializer.Deserialize<Job[]>(new StreamReader(Console.OpenStandardInput(), Encoding.UTF8).ReadToEnd());
        real.Write(JsonSerializer.Serialize(jobs.Select(Run).ToArray(), new JsonSerializerOptions { Encoder = JavaScriptEncoder.UnsafeRelaxedJsonEscaping })); real.Flush();
    }
}
