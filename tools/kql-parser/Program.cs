using Kusto.Language;
using System.Security.Cryptography;
using System.Text.Json;

// Syntax-only analysis of text. No query execution, service connection or credentials.
static string[] Errors(string text) => KustoCode.Parse(text).GetDiagnostics()
    .Where(d => string.Equals(d.Severity, "Error", StringComparison.OrdinalIgnoreCase))
    .Select(d => d.ToString()).ToArray();

if (args.Length == 1 && args[0] == "--semantic-self-test")
    return SemanticPilot.SelfTest();
if (args.Length == 3 && args[0] == "--semantic")
    return SemanticPilot.Analyze(args[1], args[2]);

if (args.Length == 1 && args[0] == "--self-test")
{
    bool passed = Errors("print result = 1").Length == 0
        && Errors("print result =").Length > 0;
    Console.WriteLine(passed ? "Parser smoke test PASS" : "Parser smoke test FAIL");
    return passed ? 0 : 1;
}
if (args.Length != 1 || !Directory.Exists(args[0]))
{
    Console.Error.WriteLine("Usage: KqlParser <detections-directory> or --self-test");
    return 2;
}
var paths = Directory.EnumerateFiles(args[0], "*.kql", SearchOption.AllDirectories)
    .OrderBy(p => p, StringComparer.Ordinal).ToArray();
if (paths.Length == 0)
{
    Console.Error.WriteLine("No KQL exports found; cannot assert syntax coverage.");
    return 2;
}
int failed = 0;
foreach (var path in paths)
{
    var bytes = File.ReadAllBytes(path);
    var source = File.ReadAllText(path);
    var errors = string.IsNullOrWhiteSpace(source) ? new[] { "Empty query" } : Errors(source);
    if (errors.Length > 0) failed++;
    Console.WriteLine(JsonSerializer.Serialize(new {
        path, sha256 = Convert.ToHexString(SHA256.HashData(bytes)).ToLowerInvariant(),
        check = "syntax_only", engine = "Microsoft.Azure.Kusto.Language 12.4.1",
        outcome = errors.Length == 0 ? "PASS" : "FAIL", errors
    }));
}
Console.WriteLine($"Syntax only: {paths.Length} files, {failed} failed. No schema, execution or independent review certification.");
return failed == 0 ? 0 : 1;
