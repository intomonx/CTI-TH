// Parse and bind KQL with the Kusto language service against tools/kql/schemas.
// Usage: node kql_check.js <schemas_dir> < [{id, kql}]   -> JSON on stdout
const fs = require('fs'), path = require('path');
require('@kusto/language-service-next/bridge.min.js');
require('@kusto/language-service-next/Kusto.Language.Bridge.min.js');
const K = Kusto.Language, S = K.Symbols;
const TYPES = {string:'string', datetime:'datetime', date:'datetime', int:'int', int32:'int', long:'long', int64:'long',
  bigint:'long', bool:'bool', boolean:'bool', real:'real', double:'real', float:'real', dynamic:'dynamic',
  guid:'guid', timespan:'timespan', decimal:'decimal'};
const STANDARD = [['_ResourceId','string'], ['_SubscriptionId','string'], ['_IsBillable','string'], ['_BilledSize','real'], ['Type','string']];
const tables = {}, sources = {};
for (const f of fs.readdirSync(process.argv[2])) {
  if (!f.endsWith('.json')) continue;
  const d = JSON.parse(fs.readFileSync(path.join(process.argv[2], f), 'utf8'));
  const cols = new Map(d.Properties.map(c => [c.Name, TYPES[String(c.Type).toLowerCase()] || 'dynamic']));
  if (!d.Name.startsWith('Device') && !d.Name.startsWith('Identity') && !d.Name.startsWith('Email') &&
      !['CloudAppEvents', 'UrlClickEvents'].includes(d.Name))
    for (const [n, t] of STANDARD) if (!cols.has(n)) cols.set(n, t);  // Log Analytics standard columns
  tables[d.Name] = cols; sources[d.Name] = d.Source;
}
const syms = Object.entries(tables).map(([n, cols]) =>
  new S.TableSymbol.$ctor4(n, [...cols].map(([c, t]) => new S.ColumnSymbol(c, S.ScalarTypes.GetSymbol(t)))));
// Sentinel workspace function used by reports (returns a watchlist table).
const fns = [new S.FunctionSymbol.$ctor14('_GetWatchlist', '{ datatable(SearchKey:string, _DTItemId:string, LastUpdatedTimeUTC:datetime, ItemStatus:string)[] }',
  [new S.Parameter.$ctor2('alias', S.ScalarTypes.String)])];
const globals = K.GlobalState.Default.WithDatabase(new S.DatabaseSymbol.$ctor1('db', syms.concat(fns)));
const list = d => { const a = []; for (let i = 0; i < d.Count; i++) { const x = d.getItem(i);
  if (x.Severity === 'Error') a.push({code: x.Code, msg: x.Message, start: x.Start}); } return a; };
const input = JSON.parse(fs.readFileSync(0, 'utf8'));
const results = input.map(q => {
  const syntax = list(K.KustoCode.Parse(q.kql).GetSyntaxDiagnostics());
  const semantic = list(K.KustoCode.ParseAndAnalyze(q.kql, globals).GetDiagnostics());
  const unknownTables = [...new Set(semantic.map(e => (e.msg.match(/^The name '([^']+)' does not refer to any known table/) || [])[1]).filter(Boolean))];
  return {id: q.id, syntax_errors: syntax, semantic_errors: semantic, unknown_tables: unknownTables};
});
process.stdout.write(JSON.stringify({engine: '@kusto/language-service-next ' + require('@kusto/language-service-next/package.json').version,
  tables_loaded: Object.keys(tables).length, results}, null, 1));
