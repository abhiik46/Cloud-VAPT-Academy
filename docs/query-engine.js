/* Independent offline query interpreter. No eval, network, cloud credentials or vendor API. */
(function (root) {
  "use strict";
  const schema = {
    storage_events: [
      "evidence_id",
      "time",
      "account",
      "requester",
      "object_key",
      "operation",
      "status",
      "response_bytes",
    ],
    asset_inventory: ["name", "cloud", "domain", "service", "severity", "public", "owner", "reviewed"],
    findings: ["id", "name", "cloud", "severity", "domain", "status"],
    ciem_permissions_with_last_access: [
      "source_cloud_resource_name",
      "action_name",
      "last_access_time",
      "cloud",
    ],
    issues: ["id", "name", "severity", "cloud", "status"],
    config: [
      "name",
      "cloud.type",
      "api.name",
      "cloud.region",
      "cloud.account",
      "severity",
      "public",
      "owner",
      "configuration.public",
    ],
  };
  const fields = (d) => (Object.prototype.hasOwnProperty.call(schema, d) ? schema[d] : null);
  function tokens(s) {
    let t = [],
      i = 0;
    while (i < s.length) {
      if (/\s/.test(s[i])) {
        i++;
        continue;
      }
      const m = s
        .slice(i)
        .match(
          /^(?:"(?:[^"\\]|\\["\\])*"|'(?:[^'\\]|\\['\\])*'|!=|>=|<=|=|>|<|\(|\)|,|-?\d+(?:\.\d+)?|[A-Za-z_][\w.-]*)/,
        );
      if (!m) throw Error("Unexpected token at character " + (i + 1));
      t.push(m[0]);
      i += m[0].length;
    }
    return t;
  }
  function literal(v) {
    if (v === undefined) throw Error("Missing value");
    if (/^["']/.test(v)) return v.slice(1, -1).replace(/\\(["'\\])/g, "$1");
    if (/^-?\d+(\.\d+)?$/.test(v)) return Number(v);
    if (v.toLowerCase() === "true") return true;
    if (v.toLowerCase() === "false") return false;
    if (v.toLowerCase() === "null") return null;
    throw Error("Quote text values: " + v);
  }
  function predicate(s, allowed) {
    const t = tokens(s),
      u = (x) => String(x || "").toLowerCase();
    let i = 0;
    function field() {
      const f = t[i++];
      if (!allowed.includes(f)) throw Error("Unknown field: " + f);
      return f;
    }
    function atom() {
      if (t[i] === "(") {
        i++;
        const p = or();
        if (t[i++] !== ")") throw Error("Missing closing parenthesis");
        return p;
      }
      const f = field(),
        op = u(t[i++]);
      if (op === "in") {
        if (t[i++] !== "(") throw Error("Expected ( after in");
        let a = [literal(t[i++])];
        while (t[i] === ",") {
          i++;
          a.push(literal(t[i++]));
        }
        if (t[i++] !== ")") throw Error("Missing )");
        return (r) => r[f] !== undefined && a.includes(r[f]);
      }
      if (!["=", "!=", ">", "<", ">=", "<=", "contains"].includes(op))
        throw Error("Unsupported operator " + op);
      const v = literal(t[i++]);
      return (r) => {
        const x = r[f];
        if (x === undefined) return false;
        switch (op) {
          case "=":
            return x === v;
          case "!=":
            return x !== v;
          case "contains":
            return typeof x === "string" && typeof v === "string" && x.includes(v);
          default:
            if (x === null || v === null || typeof x !== typeof v) return false;
            return op === ">" ? x > v : op === "<" ? x < v : op === ">=" ? x >= v : x <= v;
        }
      };
    }
    function and() {
      let p = atom();
      while (u(t[i]) === "and") {
        i++;
        const a = p,
          b = atom();
        p = (r) => a(r) && b(r);
      }
      return p;
    }
    function or() {
      let p = and();
      while (u(t[i]) === "or") {
        i++;
        const a = p,
          b = and();
        p = (r) => a(r) || b(r);
      }
      return p;
    }
    let p = or();
    if (i !== t.length) throw Error("Unexpected trailing token: " + t[i]);
    return p;
  }
  function split(s, sep) {
    let out = [],
      buf = "",
      quote = "",
      escaped = false;
    for (const c of s) {
      if (escaped) {
        buf += c;
        escaped = false;
        continue;
      }
      if (quote && c === "\\") {
        buf += c;
        escaped = true;
        continue;
      }
      if (quote) {
        buf += c;
        if (c === quote) quote = "";
        continue;
      }
      if (c === "'" || c === '"') {
        quote = c;
        buf += c;
        continue;
      }
      if (c === sep) {
        out.push(buf.trim());
        buf = "";
      } else buf += c;
    }
    if (quote) throw Error("Unclosed quote");
    out.push(buf.trim());
    return out;
  }
  function execute(lang, q, data) {
    if (typeof q !== "string" || q.length > 4000)
      throw Error("Query must contain at most 4000 characters");
    q = q.trim();
    if (!q) throw Error("Enter a query");
    if (lang === "RQL") {
      const m = q.match(/^config\s+from\s+cloud\.resource(?:\s+where\s+([\s\S]+))?$/i);
      if (!m) throw Error("Supported RQL: config from cloud.resource [where predicates]");
      const rows = data.config || [];
      return m[1] ? rows.filter(predicate(m[1], schema.config)) : rows.slice();
    }
    if (lang !== "XQL") throw Error("Choose RQL or XQL");
    const stages = split(q, "|");
    const m = stages.shift().match(/^dataset\s*=\s*([a-z_][\w]*)$/i);
    if (!m || !fields(m[1]) || m[1] === "config") throw Error("Unknown or unsupported dataset");
    let allowed = fields(m[1]).slice(),
      rows = (data[m[1]] || []).map((r) => ({ ...r }));
    for (const stage of stages) {
      let m;
      if ((m = stage.match(/^filter\s+([\s\S]+)$/i))) {
        rows = rows.filter(predicate(m[1], allowed));
      } else if ((m = stage.match(/^fields\s+(.+)$/i))) {
        const wanted = m[1].split(",").map((x) => x.trim());
        if (wanted.some((x) => !allowed.includes(x))) throw Error("Unknown projection field");
        allowed = wanted;
        rows = rows.map((r) => Object.fromEntries(wanted.map((f) => [f, r[f]])));
      } else if ((m = stage.match(/^sort\s+(asc|desc)\s+([\w.]+)$/i))) {
        const f = m[2];
        if (!allowed.includes(f)) throw Error("Unknown sort field");
        const sign = m[1].toLowerCase() === "asc" ? 1 : -1;
        rows.sort((a, b) =>
          a[f] == null
            ? b[f] == null
              ? 0
              : 1
            : b[f] == null
              ? -1
              : sign * (a[f] > b[f] ? 1 : a[f] < b[f] ? -1 : 0),
        );
      } else if ((m = stage.match(/^limit\s+(\d+)$/i))) {
        const n = Number(m[1]);
        if (n < 1 || n > 1000) throw Error("Limit must be 1–1000");
        rows = rows.slice(0, n);
      } else if ((m = stage.match(/^comp\s+count\(\)\s+as\s+([A-Za-z_]\w*)(?:\s+by\s+([\w.]+))?$/i))) {
        const alias = m[1],
          g = m[2];
        if (g && !allowed.includes(g)) throw Error("Unknown grouping field");
        if (g === alias) throw Error("Alias conflicts with group");
        if (!g) {
          rows = [{ [alias]: rows.length }];
          allowed = [alias];
        } else {
          let counts = new Map();
          for (const r of rows) counts.set(r[g], (counts.get(r[g]) || 0) + 1);
          rows = Array.from(counts, ([key, n]) => ({ [g]: key, [alias]: n }));
          allowed = [g, alias];
        }
      } else throw Error("Unsupported XQL stage: " + stage);
    }
    return rows;
  }
  root.CloudQuery = { execute, schema };
  if (typeof module !== "undefined") module.exports = root.CloudQuery;
})(typeof globalThis !== "undefined" ? globalThis : this);
