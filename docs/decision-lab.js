"use strict";

const cases = globalThis.academyCases;
const base = "https://github.com/abhiik46/Cloud-VAPT-Academy/blob/main/research/";
const byId = (id) => document.getElementById(id);
const escapeHtml = (value) =>
  String(value).replace(
    /[&<>"']/g,
    (char) =>
      ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;",
      })[char],
  );

let index = indexFromUrl();
let drafts = {};
function indexFromUrl() {
  return Math.max(
    0,
    cases.findIndex((entry) => "#" + entry.id === location.hash),
  );
}
function draft(entry) {
  return (drafts[entry.id] ??= { answer: null, evidence: [], notes: "", submitted: false });
}
function correct(entry, work) {
  if (!work.submitted) return null;
  return (
    work.answer === entry.answer &&
    (!entry.required ||
      (work.evidence.length === entry.required.length &&
        entry.required.every((id) => work.evidence.includes(id))))
  );
}
function render() {
  const entry = cases[index],
    work = draft(entry);
  const submitted = cases.filter((item) => drafts[item.id]?.submitted);
  const score = submitted.filter((item) => correct(item, drafts[item.id])).length;
  const navigation = cases
    .map(
      (item, n) =>
        `<button data-case="${n}" class="${n === index ? "active" : ""}" aria-label="Case ${n + 1}, ${escapeHtml(item.title)}" ${n === index ? 'aria-current="step"' : ""}>${n + 1}</button>`,
    )
    .join("");
  const records = entry.records
    .map(
      ([id, label, value]) =>
        `<div class="record"><small>${escapeHtml(id)} · ${escapeHtml(label)}</small><div>${escapeHtml(value)}</div></div>`,
    )
    .join("");
  const choices = entry.choices
    .map(
      (option, n) =>
        `<button class="option ${work.answer === n ? "active" : ""}" aria-pressed="${work.answer === n}" data-answer="${n}">${escapeHtml(option)}</button>`,
    )
    .join("");
  const citations = entry.required
    ? `<fieldset><legend>Cite the two decisive records</legend>
    ${entry.records.map(([id, label]) => `<label><input type="checkbox" value="${id}" data-citation ${work.evidence.includes(id) ? "checked" : ""}>${id} · ${escapeHtml(label)}</label>`).join("")}
    </fieldset><button id="check-evidence">Check conclusion and evidence</button>`
    : "";
  const passed = correct(entry, work);
  const feedback =
    passed === null
      ? ""
      : `<div role="status" class="response ${passed ? "" : "wrong"}"><strong>${passed ? "Supported" : "Reassess"}</strong>
    <p>${escapeHtml(entry.reason)}</p>${entry.required ? "<p>Decisive records: " + entry.required.join(" and ") + ".</p>" : ""}</div>`;
  byId("case").innerHTML =
    `<nav class="bar" aria-label="Evidence cases"><strong>${submitted.length} / ${cases.length} attempted</strong>
    <span>${score} correct</span>${navigation}</nav><div class="grid"><section class="panel"><p class="label">${entry.id} / ${escapeHtml(entry.provider)}</p>
    <h2>${escapeHtml(entry.title)}</h2>${records}</section><section class="panel"><h2>Decision</h2><p>${escapeHtml(entry.q)}</p>${choices}
    ${citations}<div id="feedback" aria-live="polite">${feedback}</div><label>Evidence notes<textarea id="notes" placeholder="What is missing? Who owns the retest?">${escapeHtml(work.notes)}</textarea></label>
    <p><a href="${base}${entry.source}">Read the technical chapter ↗</a></p></section></div>
    <div class="bar"><button id="reset-cases">Reset decisions</button><button id="export-worksheet">Export case worksheet</button></div>`;
}
function exportWorksheet() {
  const rows = cases.map((entry) => {
    const work = draft(entry);
    return {
      id: entry.id,
      answer: entry.choices[work.answer] ?? null,
      correct: correct(entry, work),
      notes: work.notes,
      evidence: work.evidence,
    };
  });
  const url = URL.createObjectURL(
    new Blob([JSON.stringify(rows, null, 2)], { type: "application/json" }),
  );
  const link = document.createElement("a");
  link.href = url;
  link.download = "evidence-worksheet.json";
  link.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
function evaluate(identity, boundary, resource, deny) {
  if (deny === "yes") return ["DENIED", "An applicable explicit deny prevails."];
  if ([identity, boundary, resource, deny].includes("unknown"))
    return [
      "INDETERMINATE",
      "At least one input is unknown. Gather the missing policy evidence for this conservative model.",
    ];
  if (resource === "session")
    return [
      "ALLOWED IN MODEL",
      "A direct same-account session grant supplies the allow under the stated assumptions.",
    ];
  if (boundary === "no")
    return ["DENIED", "The modeled limit omits this read for ordinary role and identity grants."];
  if (identity === "yes" || resource === "role")
    return ["ALLOWED IN MODEL", "An applicable grant exists and the modeled restrictions permit it."];
  return ["DENIED", "The supplied policies contain no applicable grant."];
}
document.addEventListener("click", (event) => {
  const button = event.target.closest("button");
  if (!button) return;
  const entry = cases[index],
    work = draft(entry);
  if (button.dataset.case !== undefined) {
    index = Number(button.dataset.case);
    history.replaceState(null, "", "#" + cases[index].id);
    render();
  } else if (button.dataset.answer !== undefined) {
    work.answer = Number(button.dataset.answer);
    work.submitted = !entry.required;
    render();
  } else if (button.id === "check-evidence") {
    if (work.answer === null || work.evidence.length !== entry.required.length) {
      byId("feedback").textContent = "Select one conclusion and two records before checking.";
      return;
    }
    work.submitted = true;
    render();
  } else if (button.id === "reset-cases") {
    drafts = {};
    index = 0;
    history.replaceState(null, "", location.pathname + location.search);
    render();
  } else if (button.id === "export-worksheet") {
    exportWorksheet();
  } else if (button.id === "evaluate") {
    const result = evaluate(
      ...["identity", "boundary", "resource", "deny"].map((id) => byId(id).value),
    );
    byId("decision").innerHTML = `<h3>${result[0]}</h3><p>${result[1]}</p>`;
  }
});
document.addEventListener("change", (event) => {
  if (!event.target.matches("[data-citation]")) return;
  const work = draft(cases[index]);
  work.evidence = Array.from(document.querySelectorAll("[data-citation]:checked"), (box) => box.value);
  work.submitted = false;
  render();
  document.querySelector(`[data-citation][value="${event.target.value}"]`).focus();
});
document.addEventListener("input", (event) => {
  if (event.target.id === "notes") draft(cases[index]).notes = event.target.value;
});
window.addEventListener("hashchange", () => {
  index = indexFromUrl();
  render();
});
render();
