using Kusto.Language;
using Kusto.Language.Symbols;
using System.Security.Cryptography;
using System.Text.Json;

internal static class SemanticPilot
{
    // Query-specific subsets of published schemas. Never infer connector availability.
    private static readonly Dictionary<string, (string Table, string Schema, string Url)> Profiles = new()
    {
        ["sentinel-cef"] = ("CommonSecurityLog",
            "(TimeGenerated:datetime, SourceIP:string, DestinationIP:string, DestinationPort:int, DeviceAction:string, DeviceVendor:string, DeviceProduct:string)",
            "https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/commonsecuritylog"),
        ["defender-network"] = ("DeviceNetworkEvents",
            "(Timestamp:datetime, DeviceId:string, DeviceName:string, RemoteIP:string, RemotePort:int, ActionType:string, InitiatingProcessFileName:string, ReportId:long)",
            "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table")
    };

    private static string[] Errors(string query, (string Table, string Schema, string Url) profile)
    {
        var globals = GlobalState.Default.WithDatabase(new DatabaseSymbol("pilot",
            new TableSymbol(profile.Table, profile.Schema)));
        return KustoCode.ParseAndAnalyze(query, globals).GetDiagnostics()
            .Where(d => string.Equals(d.Severity, "Error", StringComparison.OrdinalIgnoreCase))
            .Select(d => d.ToString()).ToArray();
    }

    internal static int SelfTest()
    {
        var profile = Profiles["sentinel-cef"];
        bool passed = Errors("CommonSecurityLog | project DestinationPort", profile).Length == 0
            && Errors("CommonSecurityLog | project NoSuchPilotColumn", profile).Length > 0
            && Errors("CommonSecurityLog | where DestinationPort == datetime(2000-01-01)", profile).Length > 0;
        Console.WriteLine(passed ? "Semantic smoke test PASS" : "Semantic smoke test FAIL");
        return passed ? 0 : 1;
    }

    internal static int Analyze(string name, string file)
    {
        if (!Profiles.TryGetValue(name, out var profile) || !File.Exists(file))
        {
            Console.Error.WriteLine("Unknown schema profile or missing query file");
            return 2;
        }
        var bytes = File.ReadAllBytes(file);
        var query = File.ReadAllText(file);
        var errors = string.IsNullOrWhiteSpace(query) ? new[] { "Empty query" } : Errors(query, profile);
        Console.WriteLine(JsonSerializer.Serialize(new {
            path = file, sha256 = Convert.ToHexString(SHA256.HashData(bytes)).ToLowerInvariant(),
            check = "semantic_schema_subset", engine = "Microsoft.Azure.Kusto.Language 12.4.1",
            profile = name, table = profile.Table, schema = profile.Schema, source = profile.Url,
            outcome = errors.Length == 0 ? "PASS" : "FAIL", errors
        }));
        return errors.Length == 0 ? 0 : 1;
    }
}
