"use strict";
const D = globalThis.AcademyData,
  Q = globalThis.CloudQuery,
  $ = (s) => document.querySelector(s),
  esc = (s) =>
    String(s ?? "").replace(
      /[&<>"']/g,
      (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c],
    );
let view = "Encyclopedia",
  filter = "",
  provider = "All",
  domain = "All",
  chosen = D.controls[0].id,
  fixture = "weak",
  language = "RQL",
  queryText = "config from cloud.resource where cloud.type = 'aws' AND public = true",
  out = null,
  err = "";
const providerList = ["All", ...new Set(D.controls.map((x) => x.provider))],
  domainList = ["All", ...new Set(D.controls.map((x) => x.domain))];
const select = (id, values, current) =>
  '<select aria-label="' +
  id +
  '" id="' +
  id +
  '">' +
  values
    .map((x) => "<option " + (x === current ? "selected" : "") + ">" + esc(x) + "</option>")
    .join("") +
  "</select>";
const search = (x) => Object.values(x).join(" ").toLowerCase().includes(filter.toLowerCase());
function visible() {
  return D.controls.filter(
    (x) =>
      (provider === "All" || x.provider === provider) &&
      (domain === "All" || x.domain === domain) &&
      search(x),
  );
}
const source = (x) =>
  '<a href="' + esc(x.source) + '" target="_blank" rel="noopener">Primary reference ↗</a>';
function filters() {
  return `<div class="filters">
    <label>Search<input id="search" placeholder="Control ID, service or keyword" value="${esc(filter)}"></label>
    <label>Provider${select("provider", providerList, provider)}</label>
    <label>Domain${select("domain", domainList, domain)}</label>
    <button id="apply">Apply</button>
  </div>`;
}

function encyclopedia() {
  const rows = visible();
  const cards = rows
    .map(
      (row) => `<article>
    <p class="label">${esc(row.id + " / " + row.provider + " / " + row.domain)}</p>
    <h3>${esc(row.service + " — " + row.title)}</h3>
    <p>${esc(row.impact)}</p>
    <details><summary>Evidence, change and retest</summary>
      <p><b>Evidence</b> · ${esc(row.evidence)}</p>
      <p><b>Change</b> · ${esc(row.remediation)}</p>
      <p><b>Retest</b> · ${esc(row.retest)}</p>
    </details>
    <div class="bar"><button data-lab="${row.id}">Open lab</button>${source(row)}</div>
  </article>`,
    )
    .join("");
  return `<h2>Vulnerability encyclopedia</h2>${filters()}
    <p class="muted" role="status">${rows.length} of ${D.controls.length} control conditions</p>
    <div class="grid">${cards}</div>`;
}

const graphNodes = new Map(D.graph.nodes.map((node) => [node.id, node]));
const pageSize = 12;
let graphPage = 0;

function relationships(id) {
  return D.graph.edges.filter((edge) => edge.to === id || edge.from === id);
}

function graph() {
  const matches = visible();
  graphPage = Math.min(graphPage, Math.max(0, Math.ceil(matches.length / pageSize) - 1));
  const start = graphPage * pageSize;
  const rows = matches.slice(start, start + pageSize);
  const selected = rows.find((control) => control.id === chosen) || rows[0];
  const heading =
    '<h2>Attack-path evidence knowledge graph</h2><p class="muted">' +
    D.graph.nodes.length +
    " nodes and " +
    D.graph.edges.length +
    " relationships. Select a condition to inspect its evidence and mitigation.</p>" +
    filters();
  const download = '<button id="graph-export">Export full graph JSON</button>';
  if (!selected) return heading + '<p role="status">No conditions match these filters.</p>' + download;
  const svg = rows
    .map((row, index) => {
      const y = 20 + index * 56;
      const edges = relationships(row.id);
      const service = graphNodes.get(edges.find((edge) => edge.relation === "review condition").from);
      const domain = graphNodes.get(edges.find((edge) => edge.relation === "classified as").to);
      const active = row.id === selected.id;
      return `<line x1="202" y1="${y + 17}" x2="240" y2="${y + 17}"/>
      <line x1="535" y1="${y + 17}" x2="574" y2="${y + 17}"/>
      <rect x="6" y="${y}" width="196" height="34" rx="5"/><text x="15" y="${y + 21}">${esc(row.provider + " / " + service.label)}</text>
      <g role="button" tabindex="0" data-node="${row.id}" aria-pressed="${active}" aria-label="${esc(row.id + " " + row.title)}">
      <title>${esc(row.title)}</title><rect x="240" y="${y}" width="295" height="34" rx="5"/>
      <text x="248" y="${y + 21}">${esc(row.id + " " + row.title.slice(0, 38))}</text></g>
      <rect x="574" y="${y}" width="175" height="34" rx="5"/><text x="584" y="${y + 21}">${esc(domain.label)}</text>`;
    })
    .join("");
  const mobile = rows
    .map(
      (row) => `<button data-node="${row.id}" aria-pressed="${row.id === selected.id}">
      <small>${esc(row.provider + " / " + row.service + " · " + row.domain)}</small>
      <span>${esc(row.id + " · " + row.title)}</span></button>`,
    )
    .join("");
  const links = relationships(selected.id)
    .map((edge) => {
      const incoming = edge.to === selected.id;
      const node = graphNodes.get(incoming ? edge.from : edge.to);
      return `<li>${esc(incoming ? node.label : selected.id)} → ${esc(edge.relation)} → ${esc(incoming ? selected.id : node.label)}</li>`;
    })
    .join("");
  return (
    heading +
    `<div class="bar pagination" tabindex="-1"><button id="graph-prev" ${start ? "" : "disabled"}>Previous conditions</button>
    <span role="status">Conditions ${start + 1}–${start + rows.length} of ${matches.length}</span>
    <button id="graph-next" ${start + rows.length < matches.length ? "" : "disabled"}>Next conditions</button></div>
    <div class="mobile-graph">${mobile}</div><div class="graph-wrap"><svg class="graph" width="100%" viewBox="0 0 760 ${rows.length * 56 + 28}" role="group"
    aria-label="Service, condition and domain"><title>Service, condition and domain</title>${svg}</svg></div>
    <section class="panel" id="detail" tabindex="-1"><p class="label">${esc(selected.id)}</p><h3>${esc(selected.title)}</h3>
    <p><b>Evidence required:</b> ${esc(selected.evidence)}</p><p>${esc(selected.impact)}</p>
    <p><b>Mitigation:</b> ${esc(selected.remediation)}</p><p><b>Retest:</b> ${esc(selected.retest)}</p>
    <details><summary>Dataset relationships</summary><ul>${links}</ul></details><div class="bar"><button data-lab="${selected.id}">Open lab</button>${source(selected)}</div></section>` +
    download
  );
}
function labs() {
  const control = D.controls.find((row) => row.id === chosen);
  const options = D.controls
    .map(
      (row) =>
        `<option value="${row.id}" ${row.id === chosen ? "selected" : ""}>${esc(row.id + " · " + row.provider + " / " + row.service + " — " + row.title)}</option>`,
    )
    .join("");
  return `<h2>Service-by-service lab</h2>
    <label for="lab">Assessment scenario</label>
    <select id="lab">${options}</select>
    <div class="grid">
      <article>
        <h3>${esc(control.title)}</h3>
        <p>${esc(control.impact)}</p>
        <div class="bar">
          <button data-fixture="weak">Weak fixture</button>
          <button data-fixture="fixed">Fixed fixture</button>
          <button data-fixture="missing">Missing evidence</button>
        </div>
        <label for="fixture">Edit the fictional JSON record</label>
        <textarea id="fixture" spellcheck="false" maxlength="4096"></textarea>
        <p id="decision" role="status"></p>
        <p class="muted">Only the Boolean field <code>${esc(control.field)}</code> is assessed. Try quoting the value or removing the field.</p>
      </article>
      <article>
        <h3>Evidence and acceptance</h3>
        <p>${esc(control.evidence)}</p>
        <p><b>Change</b> · ${esc(control.remediation)}</p>
        <p><b>Retest</b> · ${esc(control.retest)}</p>
        ${source(control)}
      </article>
    </div>`;
}

function showFixture() {
  const control = D.controls.find((row) => row.id === chosen);
  const record =
    fixture === "missing"
      ? {}
      : {
          [control.field]: fixture === "weak" ? control.weak : control.expected,
        };
  $("#fixture").value = JSON.stringify(record, null, 2);
  inspectFixture();
}

function inspectFixture() {
  const control = D.controls.find((row) => row.id === chosen);
  const result = $("#decision");
  const display = (state, message) => {
    result.dataset.state = state;
    result.textContent = message;
  };
  let record;
  try {
    record = JSON.parse($("#fixture").value);
  } catch {
    display("error", "Invalid JSON. Check the quotes, commas and braces.");
    return;
  }
  if (!record || typeof record !== "object" || Array.isArray(record)) {
    display("error", "Enter one JSON object.");
    return;
  }
  if (!Object.hasOwn(record, control.field)) {
    display("unknown", "INDETERMINATE · Missing field " + control.field);
    return;
  }
  const value = record[control.field];
  if (value === control.weak) display("review", "REVIEW REQUIRED");
  else if (value === control.expected) display("fixed", "EXPECTED FIXTURE STATE");
  else display("unknown", "INDETERMINATE · Use a Boolean value, true or false.");
}

function library(kind) {
  const cve = kind === "CVE library";
  const records = (cve ? D.cves : D.incidents).filter(search);
  const feed = cve
    ? '<p class="muted">Check current KEV membership in the <a href="https://github.com/abhiik46/Cloud-VAPT-Academy/actions/workflows/cloud-academy.yml">freshness report</a> for the latest main run.</p>'
    : "";
  return `<h2>${kind}</h2>${feed}<div class="bar"><input aria-label="Search" id="search" value="${esc(filter)}" placeholder="Search…">
    <button id="apply">Apply</button></div><p role="status">${records.length} ${records.length === 1 ? "record" : "records"}</p>
    <div class="grid">${records.map((row) => (cve ? cveCard(row) : incidentCard(row))).join("")}</div>`;
}

function cveCard(row) {
  return `<article>
    <p class="label">${esc(row.id)}</p><h3>${esc(row.component)}</h3>
    <p>${esc(row.summary)}</p>
    <p>${esc(row.affected)}</p>
    <p class="muted">${esc(row.assessment)}</p>
    ${source(row)} · <a href="${esc(row.issuer)}">CVE record ↗</a> · <a href="${esc(row.nvd)}">NVD ↗</a>
  </article>`;
}

function incidentCard(row) {
  return `<article>
    <p class="label">${esc(row.id + " / " + row.incidentPeriod)}</p>
    <h3>${esc(row.title)}</h3><p class="muted">${esc(row.attribution)}</p>
    <p>${esc(row.documented)}</p>
    <p><b>Controls</b> · ${esc(row.controls)}</p>
    <p><b>Evidence limits</b> · ${esc(row.unknown)}</p>
    <details><summary>Analyst exercise</summary><p>${esc(row.exercise)}</p></details>
    ${source(row)}
  </article>`;
}
const examples = {
  RQL: [
    "config from cloud.resource where cloud.type = 'aws' AND public = true",
    "config from cloud.resource where (cloud.type = 'azure' OR cloud.type = 'gcp') AND severity = 'High'",
  ],
  XQL: [
    "dataset = asset_inventory | filter cloud = 'aws' | fields name, service, severity | limit 5",
    "dataset = findings | filter status = 'open' | comp count() as total by cloud | sort desc total",
    "dataset = ciem_permissions_with_last_access | filter last_access_time != null | fields source_cloud_resource_name, action_name, last_access_time | limit 10",
    "dataset = storage_events\n| filter account = 'academyclose' and operation = 'GetBlob'\n| sort asc time",
  ],
};

function query() {
  const options = examples[language]
    .map(
      (sample, i) =>
        `<p><button data-example="${i}">Load ${i + 1}</button> <code>${esc(sample)}</code></p>`,
    )
    .join("");
  return `<h2>RQL / XQL query studio</h2>
    <p class="muted">The local interpreter supports selected operators and fictional datasets. Check the field list before writing a query.</p>
    <details><summary>Practice with the Azure read investigation</summary>
      <p>Find the successful GetBlob for oid-report on academyclose, reports/close.csv, on 10 December 2026 from 09:00 UTC up to but excluding 09:10 UTC. Which evidence ID supports the decision?</p>
      <button id="storage-query">Load storage events</button> <a href="decision-lab.html#LOG-AZ">Open evidence case</a>
    </details>
    <div class="bar">${select("language", ["RQL", "XQL"], language)}
      <button id="run">Execute</button>
      <button id="query-export" ${out === null ? "disabled" : ""}>Export results</button>
    </div>
    <label for="query">Query</label><textarea id="query" spellcheck="false">${esc(queryText)}</textarea>
    <details><summary>Example queries and available fields</summary>${options}
      <pre>${esc(JSON.stringify(Q.schema, null, 2))}</pre></details>
    <div id="result" aria-live="polite">${result()}</div>`;
}

function result() {
  if (err) return `<p class="error" role="alert">${esc(err)}</p>`;
  if (out === null) return '<p class="muted">Execute a query to inspect matching records.</p>';
  if (!out.length) return "<p>0 rows</p>";
  const keys = Object.keys(out[0]);
  const columns = keys.map((key) => `<th scope="col">${esc(key)}</th>`).join("");
  const rows = out
    .map((row) => {
      const cells = keys
        .map((key) => `<td>${esc(row[key] === null ? "null" : row[key])}</td>`)
        .join("");
      return `<tr>${cells}</tr>`;
    })
    .join("");
  return `<p>${out.length} ${out.length === 1 ? "row" : "rows"}</p>
    <div class="tablewrap"><table><thead><tr>${columns}</tr></thead><tbody>${rows}</tbody></table></div>`;
}

const pages = {
  Encyclopedia: encyclopedia,
  "Knowledge graph": graph,
  "Service labs": labs,
  "CVE library": () => library("CVE library"),
  Incidents: () => library("Incidents"),
  "Query studio": query,
};

function render() {
  $("#tabs").innerHTML = Object.keys(pages)
    .map((name) => `<button data-tab="${name}" aria-pressed="${view === name}">${name}</button>`)
    .join("");
  $("#main").innerHTML = pages[view]();
  if (view === "Service labs") showFixture();
}

function download(name, data) {
  const url = URL.createObjectURL(
    new Blob([JSON.stringify(data, null, 2)], { type: "application/json" }),
  );
  const link = document.createElement("a");
  link.href = url;
  link.download = name;
  link.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

function chooseNode(id) {
  chosen = id;
  fixture = "weak";
  render();
  $("#detail").focus();
}

function updateQuery(text, execute = false) {
  queryText = text;
  out = null;
  err = "";
  if (execute) {
    try {
      out = Q.execute(language, queryText, D.queryData);
    } catch (error) {
      err = error.message;
    }
  }
  $("#result").innerHTML = result();
  $("#query-export").disabled = out === null;
}

function switchLanguage(next, example = 0) {
  language = next;
  queryText = examples[language][example];
  out = null;
  err = "";
  render();
  $("#query").focus();
}

document.addEventListener("click", (event) => {
  const node = event.target.closest("[data-node]");
  if (node) return chooseNode(node.dataset.node);
  const button = event.target.closest("button");
  if (!button) return;
  if (button.dataset.tab) {
    view = button.dataset.tab;
    filter = "";
    render();
    $("#tabs [aria-pressed=true]").focus({ preventScroll: true });
  } else if (button.dataset.lab) {
    chosen = button.dataset.lab;
    fixture = "weak";
    view = "Service labs";
    render();
    $("#lab").focus();
  } else if (button.id === "graph-next" || button.id === "graph-prev") {
    graphPage += button.id === "graph-next" ? 1 : -1;
    render();
    $(".pagination").focus({ preventScroll: true });
  } else if (button.id === "apply") {
    graphPage = 0;
    filter = $("#search").value.trim();
    provider = $("#provider")?.value || provider;
    domain = $("#domain")?.value || domain;
    render();
    $("#search").focus({ preventScroll: true });
  } else if (button.dataset.fixture) {
    fixture = button.dataset.fixture;
    showFixture();
  } else if (button.id === "graph-export") {
    download("cloud-knowledge-graph.json", D.graph);
  } else if (button.id === "run") {
    updateQuery($("#query").value, true);
  } else if (button.id === "storage-query") {
    switchLanguage("XQL", 3);
  } else if (button.dataset.example !== undefined) {
    $("#query").value = examples[language][Number(button.dataset.example)];
    updateQuery($("#query").value);
    $("#query").focus();
  } else if (button.id === "query-export" && out !== null) {
    download("query-results.json", out);
  }
});

document.addEventListener("input", (event) => {
  if (event.target.id === "fixture") inspectFixture();
  if (event.target.id === "query") updateQuery(event.target.value);
});

document.addEventListener("change", (event) => {
  if (event.target.id === "lab") {
    chosen = event.target.value;
    fixture = "weak";
    render();
    $("#lab").focus({ preventScroll: true });
  }
  if (event.target.id === "language") switchLanguage(event.target.value);
});

document.addEventListener("keydown", (event) => {
  const node = event.target.closest("svg [data-node]");
  if ((event.key === "Enter" || event.key === " ") && node) {
    event.preventDefault();
    chooseNode(node.dataset.node);
  }
  if (event.key === "Enter" && event.target.id === "search") $("#apply").click();
});
render();
