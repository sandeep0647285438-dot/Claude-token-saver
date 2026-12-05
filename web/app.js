"use strict";

const FIELD_IDS = [
  "goal",
  "completed",
  "currentState",
  "facts",
  "errors",
  "files",
  "nextStep"
];

const STORAGE_KEY = "token-saver-toolbox-v1";

const STARTERS = {
  concise: [
    "Use the token-saver skill in short mode.",
    "Lead with the answer and avoid repeated background.",
    "Preserve exact commands, filenames, errors, and important warnings.",
    "Ask for the complete answer only when I write: full."
  ].join("\n"),

  coding: [
    "Use the token-saver skill in code mode.",
    "Give the smallest correct code change.",
    "Label every change with its filename.",
    "Do not reprint unchanged files.",
    "Include required imports, setup, and one verification step.",
    "Never claim tests passed unless you actually ran them."
  ].join("\n"),

  debugging: [
    "Use the token-saver skill in debug mode.",
    "Separate observed facts from hypotheses.",
    "Start with the most likely cause.",
    "Suggest one focused diagnostic and the smallest safe fix.",
    "Preserve exact error messages.",
    "Do not request the whole repository when only relevant files are needed."
  ].join("\n"),

  learning: [
    "Use the token-saver skill while teaching me.",
    "Explain one concept at a time in plain language.",
    "Give one small example and one short practice question.",
    "Wait for my answer before continuing.",
    "Keep essential corrections and safety information."
  ].join("\n")
};

let saveTimer;

function byId(id) {
  return document.getElementById(id);
}

function clean(text) {
  return String(text)
    .replace(/\r\n/g, "\n")
    .replace(/[ \t]+$/gm, "")
    .replace(/\n{3,}/g, "\n\n")
    .trim();
}

function readField(id) {
  return clean(byId(id).value);
}

function roughTokens(text) {
  const trimmed = text.trim();
  if (!trimmed) return 0;

  const words = trimmed.split(/\s+/u).length;
  return Math.max(
    1,
    Math.ceil(trimmed.length / 4),
    Math.ceil(words * 1.3)
  );
}

function formatNumber(number) {
  return new Intl.NumberFormat().format(number);
}

function setStatus(message, isError = false) {
  const status = byId("status");
  status.textContent = message;
  status.dataset.state = isError ? "error" : "ok";
}

function toBullets(text) {
  const lines = clean(text).split("\n").filter(Boolean);

  if (lines.length === 0) {
    return "- None provided.";
  }

  return lines
    .map((line) => (/^(?:[-*]|\d+\.)\s+/.test(line) ? line : `- ${line}`))
    .join("\n");
}

function makeSection(title, text) {
  return `## ${title}\n${toBullets(text)}`;
}

function updateOutputStats() {
  const text = byId("output").value;
  const words = text.trim() ? text.trim().split(/\s+/u).length : 0;

  byId("outputStats").textContent =
    `${formatNumber(text.length)} characters · ` +
    `${formatNumber(words)} words · ` +
    `roughly ${formatNumber(roughTokens(text))} tokens`;
}

function updateEstimate() {
  const text = byId("estimatorInput").value;
  const words = text.trim() ? text.trim().split(/\s+/u).length : 0;

  byId("estimateStats").textContent =
    `${formatNumber(text.length)} characters · ` +
    `${formatNumber(words)} words · ` +
    `${formatNumber(text ? text.split("\n").length : 0)} lines · ` +
    `roughly ${formatNumber(roughTokens(text))} tokens`;
}

function saveNow() {
  try {
    const fields = {};
    for (const id of FIELD_IDS) {
      fields[id] = byId(id).value;
    }

    localStorage.setItem(
      STORAGE_KEY,
      JSON.stringify({
        mode: byId("mode").value,
        fields,
        output: byId("output").value
      })
    );
  } catch {
    // The app remains usable when storage is disabled or full.
  }
}

function scheduleSave() {
  clearTimeout(saveTimer);
  saveTimer = setTimeout(saveNow, 300);
}

function restoreSavedData() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || "null");
    if (!saved || typeof saved !== "object") return;

    const fields = saved.fields || {};
    for (const id of FIELD_IDS) {
      if (typeof fields[id] === "string") {
        byId(id).value = fields[id];
      }
    }

    if (
      typeof saved.output === "string"
    ) {
      byId("output").value = saved.output;
    }

    const validModes = Array.from(byId("mode").options).map(
      (option) => option.value
    );

    if (validModes.includes(saved.mode)) {
      byId("mode").value = saved.mode;
    }
  } catch {
    // Ignore malformed or unavailable local storage.
  }
}

function buildHandoff() {
  if (!readField("goal")) {
    setStatus("Add a goal before building the handoff.", true);
    byId("goal").focus();
    return;
  }

  const sections = [
    ["Goal", "goal"],
    ["Completed work", "completed"],
    ["Current state", "currentState"],
    ["Important facts and constraints", "facts"],
    ["Relevant files", "files"],
    ["Errors and open problems", "errors"],
    ["Next action", "nextStep"]
  ];

  const body = sections
    .map(([title, id]) => makeSection(title, readField(id)))
    .join("\n\n");

  byId("output").value = [
    "# Conversation Handoff",
    "Continue from this summary instead of resending the entire old conversation.",
    body,
    [
      "## Instructions for the next chat",
      "- Preserve the stated constraints.",
      "- Do not repeat completed work.",
      "- Begin with the next concrete action.",
      "- Ask for more information only when essential."
    ].join("\n")
  ].join("\n\n");

  updateOutputStats();
  saveNow();
  setStatus("Handoff created. Copy it into a new Claude chat.");
}

function createStarterPrompt() {
  const mode = byId("mode").value;
  byId("output").value = STARTERS[mode] || STARTERS.concose || STARTERS.concise;
  updateOutputStats();
  saveNow();
  setStatus("Starter prompt created.");
}

function fallbackCopy() {
  const output = byId("output");
  output.focus();
  output.select();
  output.setSelectionRange(0, output.value.length);

  if (!document.execCommand("copy")) {
    throw new Error("Copy failed");
  }
}

async function copyOutput() {
  const text = byId("output").value;

  if (!text) {
    setStatus("There is no output to copy.", true);
    return;
  }

  try {
    if (navigator.clipboard && window.isSecureContext) {
      await navigator.clipboard.writeText(text);
    } else {
      fallbackCopy();
    }
    setStatus("Copied to the clipboard.");
  } catch {
    setStatus(
      "Automatic copy failed. Select the output and copy it manually.",
      true
    );
  }
}

function downloadFile(filename, content, type) {
  const blob = new Blob([content], { type });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");

  link.href = url;
  link.download = filename;
  document.body.appendChild(link);
  link.click();
  link.remove();

  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

function downloadMarkdown() {
  const output = byId("output").value;

  if (!output) {
    setStatus("Create some output before downloading.", true);
    return;
  }

  downloadFile(
    "token-saver-output.md",
    output,
    "text/markdown;charset=utf-8"
  );
  setStatus("Markdown download started.");
}

function downloadJson() {
  const fields = {};

  for (const id of FIELD_IDS) {
    fields[id] = readField(id);
  }

  const data = {
    exportedAt: new Date().toISOString(),
    mode: byId("mode").value,
    fields,
    output: byId("output").value
  };

  downloadFile(
    "token-saver-handoff.json",
    JSON.stringify(data, null, 2),
    "application/json;charset=utf-8"
  );
  setStatus("JSON download started.");
}

function clearSavedData() {
  if (!window.confirm("Clear all saved handoff fields and output?")) {
    return;
  }

  for (const id of FIELD_IDS) {
    byId(id).value = "";
  }

  byId("output").value = "";

  try {
    localStorage.removeItem(STORAGE_KEY);
  } catch {
    // Ignore storage errors.
  }

  updateOutputStats();
  setStatus("Saved fields and output cleared.");
}

byId("buildHandoff").addEventListener("click", buildHandoff);
byId("makePrompt").addEventListener("click", createStarterPrompt);
byId("copyOutput").addEventListener("click", copyOutput);
byId("downloadMarkdown").addEventListener("click", downloadMarkdown);
byId("downloadJson").addEventListener("click", downloadJson);
byId("clearFields").addEventListener("click", clearSavedData);
byId("estimatorInput").addEventListener("input", updateEstimate);

byId("output").addEventListener("input", () => {
  updateOutputStats();
  scheduleSave();
});

byId("mode").addEventListener("change", saveNow);

for (const id of FIELD_IDS) {
  byId(id).addEventListener("input", scheduleSave);
}

restoreSavedData();
updateOutputStats();
updateEstimate();

if (
  "serviceWorker" in navigator &&
  ["http:", "https:"].includes(window.location.protocol)
) {
  window.addEventListener("load", () => {
    navigator.serviceWorker
      .register("./service-worker.js")
      .catch(() => {
        // The toolbox still works without offline caching.
      });
  });
}