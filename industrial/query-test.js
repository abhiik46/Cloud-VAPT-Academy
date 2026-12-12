const assert = require("node:assert/strict");
const Q = require("../docs/query-engine.js");
require("../docs/research-data.js");
const D = globalThis.AcademyData;
const rows = D.queryData;
assert.equal(Q.execute("RQL", "config from cloud.resource", rows).length, D.controls.length);
assert.ok(
  Q.execute("RQL", "config from cloud.resource where cloud.type = 'aws' AND public = true", rows).every(
    (r) => r["cloud.type"] === "aws" && r.public,
  ),
);
assert.ok(
  Q.execute(
    "RQL",
    "config from cloud.resource where (cloud.type = 'azure' OR cloud.type = 'gcp') AND severity = 'High'",
    rows,
  ).every((r) => ["azure", "gcp"].includes(r["cloud.type"]) && r.severity === "High"),
);
assert.equal(Q.execute("XQL", "dataset = asset_inventory | limit 2", rows).length, 2);
assert.deepEqual(
  Object.keys(Q.execute("XQL", "dataset = asset_inventory | fields name, cloud | limit 1", rows)[0]),
  ["name", "cloud"],
);
assert.equal(
  Q.execute("XQL", "dataset = findings | comp count() as total", rows)[0].total,
  D.controls.length,
);
assert.equal(
  Q.execute("XQL", "dataset = findings | comp count() as total by cloud", rows).reduce(
    (a, r) => a + r.total,
    0,
  ),
  D.controls.length,
);
assert.ok(
  Q.execute(
    "XQL",
    "dataset = ciem_permissions_with_last_access | filter last_access_time != null",
    rows,
  ).every((r) => r.last_access_time !== null),
);
assert.ok(
  Q.execute("XQL", "dataset = asset_inventory | filter cloud in ('aws','azure')", rows).every((r) =>
    ["aws", "azure"].includes(r.cloud),
  ),
);
for (const q of [
  "dataset = nonexistent",
  "dataset = asset_inventory | limit 0",
  "dataset = asset_inventory | filter invalid = true",
  "dataset = asset_inventory | fields invalid",
  "dataset = asset_inventory | filter name = 'x' garbage",
])
  assert.throws(() => Q.execute("XQL", q, rows));

for (const [dataset, fields] of Object.entries(Q.schema)) {
  assert.ok(rows[dataset].length, dataset);
  for (const row of rows[dataset]) {
    assert.deepEqual(Object.keys(row).sort(), [...fields].sort(), dataset);
  }
}
const allIds = D.controls.map((control) => control.id).sort();
assert.deepEqual(rows.findings.map((row) => row.id).sort(), allIds);
assert.deepEqual(rows.asset_inventory.map((row) => row.name.split(" ")[0]).sort(), allIds);
assert.deepEqual(rows.config.map((row) => row.name.split(" ")[0]).sort(), allIds);
const events = (query) => Q.execute("XQL", "dataset = storage_events | " + query, rows);
const read = events(`filter time >= '2026-12-10T09:00:00Z' and time < '2026-12-10T09:10:00Z'
   and account = 'academyclose' and operation = 'GetBlob'
   and object_key = 'reports/close.csv' and requester = 'oid-report' and status = 200
   | fields evidence_id, response_bytes`);
assert.deepEqual(read, [{ evidence_id: "Z3", response_bytes: 384 }]);
assert.deepEqual(events("filter requester = null | fields evidence_id"), [{ evidence_id: "Z8" }]);
assert.deepEqual(events("filter response_bytes > 1000 | comp count() as total"), [{ total: 0 }]);
assert.deepEqual(events("filter status = 403 | fields evidence_id"), [{ evidence_id: "Z2" }]);
assert.deepEqual(events("filter object_key contains 'logs|reports'"), []);
assert.deepEqual(events("sort desc response_bytes | limit 1 | fields evidence_id"), [
  { evidence_id: "Z8" },
]);
assert.throws(() => Q.execute("XQL", "dataset = constructor", rows), /Unknown or unsupported dataset/);
assert.throws(() => events("fields requester | filter status = 200"), /Unknown field/);
assert.throws(() => events("comp count() as status by status"), /conflicts/);
assert.throws(() => events("filter object_key = 'unterminated"), /Unclosed quote/);
console.log("Query schemas, projections, aggregation, filtering and storage timeline passed");
