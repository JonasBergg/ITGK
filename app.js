/* TDT4110 eksamensøving – enkel SPA uten byggesteg. Python kjøres i en Web Worker med Pyodide. */
"use strict";

const PYODIDE_URL = "https://cdn.jsdelivr.net/pyodide/v0.26.4/full/";
const RUN_TIMEOUT = 20000;

const EXAMS = [
  { id: "S26", name: "Sommer 2026", short: "Sommer 26" },
  { id: "H25", name: "Høst 2025 (formiddag)", short: "Høst 25" },
  { id: "K25", name: "Kontinuasjon 2025", short: "Kont 25" },
  { id: "H24", name: "Høst 2024 (sett 1)", short: "Høst 24" },
  { id: "K24", name: "Kontinuasjon august 2024", short: "Kont 24" },
  { id: "H23", name: "Høst 2023 (13. des.)", short: "Høst 23" },
];
const EXAM_IDS = EXAMS.map(e => e.id);
const examName = id => (EXAMS.find(e => e.id === id) || {}).short || id;
const isExam = id => EXAM_IDS.includes(id);
const TOPIC = Object.fromEntries(TOPICS.map(t => [t.id, t]));
const topicTitle = id => (TOPIC[id] || { title: id }).title;

/* ---------------- små hjelpere ---------------- */
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const store = {
  get(k, d) { try { const v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
  set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} },
  del(k) { try { localStorage.removeItem(k); } catch (e) {} },
};
let progress = store.get("itgk.progress", { tasks: {}, quiz: {} });
progress.tasks = progress.tasks || {}; progress.quiz = progress.quiz || {};
const saveProgress = () => store.set("itgk.progress", progress);
function toast(msg) {
  const t = document.createElement("div"); t.className = "toast"; t.textContent = msg;
  document.body.appendChild(t); setTimeout(() => t.remove(), 2200);
}
function highlight(el) {
  if (window.CodeMirror && CodeMirror.runMode) {
    const txt = el.textContent; el.textContent = ""; el.classList.add("cm-s-default");
    CodeMirror.runMode(txt, "python", el);
  }
}
function parseHash() {
  const h = location.hash.replace(/^#\/?/, "");
  const [path, qs] = h.split("?");
  const parts = path.split("/").filter(Boolean);
  const q = Object.fromEntries(new URLSearchParams(qs || ""));
  return { parts, q };
}
function setQuery(q) {
  const { parts } = parseHash();
  const s = new URLSearchParams(Object.entries(q).filter(([, v]) => v)).toString();
  history.replaceState(null, "", "#/" + parts.join("/") + (s ? "?" + s : ""));
}
const taskStatus = id => {
  const p = progress.tasks[id];
  if (!p) return null;
  if (p.solved) return "ok";
  return p.passed > 0 ? "part" : "bad";
};
const statusBadge = id => {
  const s = taskStatus(id), p = progress.tasks[id];
  if (!s) return "";
  if (s === "ok") return `<span class="badge ok">✓ Løst</span>`;
  return `<span class="badge ${s}">${p.passed}/${p.total} tester</span>`;
};

/* ---------------- Python-motor (Web Worker + Pyodide) ---------------- */
const WORKER_SRC = `
importScripts(${JSON.stringify(PYODIDE_URL)} + "pyodide.js");
let py;
const HELPERS = ${JSON.stringify(`
import sys, io, builtins, traceback, base64, os, importlib.util
os.environ["MPLBACKEND"] = "Agg"

def _fmt_exc(e):
    if isinstance(e, SyntaxError):
        pil = " " * max((e.offset or 1) - 1, 0)
        return f"  Linje {e.lineno}\\n    {(e.text or '').rstrip()}\\n    {pil}^\\n{type(e).__name__}: {e.msg}"
    tb = traceback.extract_tb(e.__traceback__)
    frames = [f for f in tb if f.filename == "<din kode>"]
    lines = ["Traceback (siste kall sist):"]
    for f in frames:
        hvor = "hovedprogrammet" if f.name == "<module>" else f.name + "()"
        lines.append(f"  Linje {f.lineno}, i {hvor}\\n    {f.line}")
    lines.append(f"{type(e).__name__}: {e}")
    return "\\n".join(lines)

def _prep_mpl():
    if importlib.util.find_spec("matplotlib") is None:
        return
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.close("all")
    plt.show = lambda *a, **k: None

def _figs():
    if "matplotlib.pyplot" not in sys.modules:
        return []
    plt = sys.modules["matplotlib.pyplot"]
    out = []
    for n in plt.get_fignums():
        buf = io.BytesIO()
        plt.figure(n).savefig(buf, format="png", dpi=100, bbox_inches="tight")
        out.append(base64.b64encode(buf.getvalue()).decode())
    plt.close("all")
    return out

def _run_user(src, stdin_text):
    lines = stdin_text.split("\\n") if stdin_text else []
    if lines and lines[-1] == "":
        lines.pop()
    def _inp(prompt=""):
        sys.stdout.write(str(prompt))
        if not lines:
            sys.stdout.write("\\n")
            raise EOFError("input() ble kalt, men det er ikke flere linjer i feltet «Input (stdin)». Skriv inn én linje per input().")
        v = lines.pop(0)
        sys.stdout.write(v + "\\n")
        return v
    builtins.input = _inp
    _prep_mpl()
    ns = {"__name__": "__main__"}
    err = None
    import linecache
    linecache.cache["<din kode>"] = (len(src), None, src.splitlines(True), "<din kode>")
    try:
        exec(compile(src, "<din kode>", "exec"), ns)
    except SystemExit:
        pass
    except BaseException as e:
        err = _fmt_exc(e)
    sys.stdout.flush()
    return err
`)};
const ready = (async () => {
  py = await loadPyodide({ indexURL: ${JSON.stringify(PYODIDE_URL)} });
  py.setStdout({ batched: s => postMessage({ type: "out", text: s + "\\n" }) });
  py.setStderr({ batched: s => postMessage({ type: "out", text: s + "\\n", err: true }) });
  py.runPython(HELPERS);
  postMessage({ type: "ready" });
})().catch(e => postMessage({ type: "fatal", error: String(e) }));
let runner = false;
onmessage = async (ev) => {
  const m = ev.data;
  try {
    await ready;
    if (m.runner && !runner) { py.runPython(m.runner); runner = true; }
    const src = (m.code || "") + "\\n" + (m.extra || "");
    const pk = new Set(m.packages || []);
    if (/^\\s*(import|from)\\s+numpy/m.test(src)) pk.add("numpy");
    if (/^\\s*(import|from)\\s+matplotlib/m.test(src)) pk.add("matplotlib");
    if (pk.size) { postMessage({ type: "status", text: "Laster " + [...pk].join(", ") + " …" }); await py.loadPackage([...pk], { messageCallback: () => {} }); }
    postMessage({ type: "started" });
    if (m.kind === "run") {
      const err = py.globals.get("_run_user")(m.code, m.stdin || "");
      const figs = py.globals.get("_figs")().toJs();
      postMessage({ type: "done", id: m.id, error: err || null, figs });
    } else {
      py.globals.get("_prep_mpl")();
      const res = py.globals.get("run_tests")(m.code, m.tests);
      py.runPython("import sys; sys.stdout.flush()");
      const figs = py.globals.get("_figs")().toJs();
      postMessage({ type: "done", id: m.id, result: JSON.parse(res), figs });
    }
  } catch (e) {
    postMessage({ type: "done", id: m.id, error: "Intern feil: " + String(e && e.message || e) });
  }
};
`;

const Py = {
  worker: null, ready: false, busy: false, cur: null, seq: 0, listeners: new Set(),
  start() {
    if (this.worker) return;
    const blob = new Blob([WORKER_SRC], { type: "text/javascript" });
    this.worker = new Worker(URL.createObjectURL(blob));
    this.ready = false; this.status("loading", "Laster Python …");
    this.worker.onmessage = e => this.onmsg(e.data);
    this.worker.onerror = e => { this.status("", "Python-feil"); console.error(e); };
  },
  status(cls, txt) {
    const el = $("#pystatus"); if (!el) return;
    el.className = "pystatus " + cls; $(".txt", el).textContent = txt;
  },
  onmsg(m) {
    if (m.type === "ready") { this.ready = true; this.status("ready", "Python klar"); return; }
    if (m.type === "fatal") { this.status("", "Kunne ikke laste Python"); toast("Kunne ikke laste Python: " + m.error); return; }
    const c = this.cur; if (!c) return;
    if (m.type === "out") c.onOut && c.onOut(m.text, m.err);
    else if (m.type === "status") c.onStatus && c.onStatus(m.text);
    else if (m.type === "started") { clearTimeout(c.timer); c.timer = setTimeout(() => this.timeout(), RUN_TIMEOUT); }
    else if (m.type === "done" && m.id === c.id) {
      clearTimeout(c.timer); this.cur = null; this.busy = false; this.status("ready", "Python klar");
      c.resolve(m);
    }
  },
  timeout() { this.kill(`Tidsavbrudd etter ${RUN_TIMEOUT / 1000} sekunder – har du en uendelig løkke?`); },
  kill(msg) {
    const c = this.cur;
    if (this.worker) this.worker.terminate();
    this.worker = null; this.cur = null; this.busy = false;
    if (c) { clearTimeout(c.timer); c.resolve({ error: msg || "Kjøringen ble stoppet.", stopped: true }); }
    this.start();
  },
  exec(msg, cbs = {}) {
    this.start();
    if (this.busy) return Promise.resolve({ error: "Python er opptatt. Vent eller trykk Stopp." });
    this.busy = true; this.status("busy", this.ready ? "Kjører …" : "Laster Python …");
    const id = ++this.seq;
    return new Promise(resolve => {
      this.cur = { id, resolve, ...cbs, timer: setTimeout(() => this.timeout(), RUN_TIMEOUT + 90000) };
      this.worker.postMessage({ ...msg, id, runner: RUNNER_PY });
    });
  },
};

/* ---------------- kodeeditor ---------------- */
function makeEditor(host, value, onChange, keys = {}) {
  if (window.CodeMirror) {
    const cm = CodeMirror(host, {
      value, mode: "python", lineNumbers: true, indentUnit: 4, tabSize: 4, indentWithTabs: false,
      matchBrackets: true, autoCloseBrackets: true, viewportMargin: 20,
      extraKeys: {
        Tab: c => c.somethingSelected() ? c.indentSelection("add") : c.replaceSelection("    ", "end"),
        "Shift-Tab": c => c.indentSelection("subtract"),
        "Ctrl-/": "toggleComment", "Cmd-/": "toggleComment",
        "Ctrl-Enter": () => keys.run && keys.run(), "Cmd-Enter": () => keys.run && keys.run(),
        "Shift-Enter": () => keys.test && keys.test(),
      },
    });
    cm.on("change", () => onChange && onChange(cm.getValue()));
    return { get: () => cm.getValue(), set: v => cm.setValue(v), focus: () => cm.focus(), refresh: () => cm.refresh() };
  }
  const ta = document.createElement("textarea"); ta.className = "fallback-editor"; ta.value = value; ta.spellcheck = false;
  ta.addEventListener("input", () => onChange && onChange(ta.value));
  ta.addEventListener("keydown", e => {
    if (e.key === "Tab") { e.preventDefault(); const s = ta.selectionStart; ta.setRangeText("    ", s, ta.selectionEnd, "end"); onChange && onChange(ta.value); }
    if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); keys.run && keys.run(); }
    if (e.key === "Enter" && e.shiftKey) { e.preventDefault(); keys.test && keys.test(); }
  });
  host.appendChild(ta);
  return { get: () => ta.value, set: v => { ta.value = v; }, focus: () => ta.focus(), refresh() {} };
}

/* Felles kode-panel: editor + stdin + konsoll, valgfritt testknapp */
function codePanel(host, opts) {
  host.innerHTML = `
    <div class="editorwrap">
      <div class="edbar">
        <span class="fname">${esc(opts.filename || "main.py")}</span><span class="spacer"></span>
        ${opts.extraButtons || ""}
        <button class="btn" data-a="stop" hidden>■ Stopp</button>
        <button class="btn" data-a="run" title="Ctrl/Cmd + Enter">▶ Kjør <kbd>Ctrl↵</kbd></button>
        ${opts.tests ? `<button class="btn primary" data-a="test" title="Shift + Enter">✓ Test <kbd>⇧↵</kbd></button>` : ""}
      </div>
      <div class="edhost"></div>
      <details class="stdin" ${opts.stdin ? "open" : ""}><summary>Input (stdin) – én linje per input()</summary><textarea spellcheck="false" placeholder="Skriv det programmet skal få fra input(), én verdi per linje">${esc(opts.stdin || "")}</textarea></details>
    </div>
    <div class="console"><div class="head"><span>Utdata</span><span class="spacer"></span><span class="st"></span><button class="btn ghost small" data-a="clear" style="padding:2px 8px">Tøm</button></div><pre class="out"><span class="info">Trykk «Kjør» for å kjøre koden${opts.tests ? ", eller «Test» for å sjekke den mot testene" : ""}.</span></pre><div class="figs"></div></div>
    <div class="testres"></div>`;
  const out = $(".out", host), figs = $(".figs", host), st = $(".st", host), stdin = $("textarea", $(".stdin", host));
  const btnRun = $('[data-a="run"]', host), btnTest = $('[data-a="test"]', host), btnStop = $('[data-a="stop"]', host);
  const ed = makeEditor($(".edhost", host), opts.code, opts.onChange, { run: () => run(), test: () => test() });
  if (opts.height) $$(".CodeMirror, .fallback-editor", host).forEach(e => e.style.height = opts.height);
  const write = (t, cls) => { const s = document.createElement("span"); if (cls) s.className = cls; s.textContent = t; out.appendChild(s); out.scrollTop = out.scrollHeight; };
  const busy = on => { btnRun.disabled = on; if (btnTest) btnTest.disabled = on; btnStop.hidden = !on; };
  const showFigs = list => { (list || []).forEach(b => { const i = new Image(); i.src = "data:image/png;base64," + b; i.alt = "Plott"; figs.appendChild(i); }); };
  async function run() {
    if (Py.busy) return;
    out.textContent = ""; figs.innerHTML = ""; busy(true);
    st.textContent = Py.ready ? "kjører …" : "laster Python (første gang tar litt tid) …";
    const t0 = performance.now();
    const r = await Py.exec({ kind: "run", code: ed.get(), stdin: stdin.value, packages: opts.packages || [] },
      { onOut: (t, e) => write(t, e ? "err" : ""), onStatus: s => st.textContent = s });
    busy(false);
    if (r.error) write((out.textContent && !out.textContent.endsWith("\n") ? "\n" : "") + r.error, "err");
    else if (!out.textContent && !(r.figs || []).length) write("(ingen utskrift)", "info");
    showFigs(r.figs);
    st.textContent = r.stopped ? "stoppet" : `ferdig på ${((performance.now() - t0) / 1000).toFixed(2)} s`;
  }
  async function test() {
    if (!opts.tests || Py.busy) return;
    out.textContent = ""; figs.innerHTML = ""; busy(true);
    const tr = $(".testres", host); tr.innerHTML = "";
    st.textContent = Py.ready ? "tester …" : "laster Python …";
    const extra = opts.tests.map(t => t.setup || "").join("\n");
    const r = await Py.exec({ kind: "test", code: ed.get(), tests: JSON.stringify(opts.tests), extra, packages: opts.packages || [] },
      { onOut: (t, e) => write(t, e ? "err" : ""), onStatus: s => st.textContent = s });
    busy(false); st.textContent = "";
    showFigs(r.figs);
    if (r.error) { write(r.error, "err"); return; }
    const res = r.result;
    if (res.out) write(res.out);
    if (!out.textContent) write("(testene ga ingen utskrift)", "info");
    if (res.fatal) { tr.innerHTML = `<div class="tests"><div class="summary bad">✗ ${esc(res.fatal)}</div></div>`; opts.onTested && opts.onTested(0, opts.tests.length); return; }
    const passed = res.results.filter(x => x.ok).length, total = res.results.length;
    tr.innerHTML = `<div class="tests"><div class="summary ${passed === total ? "ok" : "bad"}">${passed === total ? "✓ Alle testene passerte!" : `✗ ${passed} av ${total} tester passerte`}</div>` +
      res.results.map(x => `<div class="test ${x.ok ? "ok" : "bad"}"><div class="d">${x.ok ? "✓" : "✗"} ${esc(x.desc)}</div>${x.msg ? `<pre>${esc(x.msg)}</pre>` : ""}${!x.ok && x.out ? `<pre>${esc("Utskrift:\n" + x.out)}</pre>` : ""}</div>`).join("") + "</div>";
    opts.onTested && opts.onTested(passed, total);
  }
  btnRun.onclick = run; if (btnTest) btnTest.onclick = test;
  btnStop.onclick = () => Py.kill("Kjøringen ble stoppet.");
  $('[data-a="clear"]', host).onclick = () => { out.textContent = ""; figs.innerHTML = ""; };
  return { editor: ed, run, test, setStdin: v => { stdin.value = v; } };
}

/* ---------------- sider ---------------- */
const app = () => $("#app");

function pageHome() {
  const solved = TASKS.filter(t => taskStatus(t.id) === "ok").length;
  const qAns = QUIZ.filter(q => progress.quiz[q.id]).length;
  const qOk = QUIZ.filter(q => progress.quiz[q.id] && progress.quiz[q.id].ok).length;
  const pct = (a, b) => b ? Math.round(100 * a / b) : 0;
  const topicStats = TOPICS.map(t => {
    const ts = TASKS.filter(x => x.topics.includes(t.id)), qs = QUIZ.filter(x => x.topic === t.id);
    const done = ts.filter(x => taskStatus(x.id) === "ok").length + qs.filter(x => progress.quiz[x.id] && progress.quiz[x.id].ok).length;
    return { t, n: ts.length, nq: qs.length, done, tot: ts.length + qs.length };
  });
  app().innerHTML = `
  <section class="hero">
    <div>
      <h1>Eksamensøving i TDT4110</h1>
      <p class="lead">Øv på ekte eksamensoppgaver fra ITGK med en kodearena som kjører Python rett i nettleseren. Skriv koden, trykk <b>Test</b>, og få beskjed med en gang om løsningen din er riktig.</p>
      <div class="row" style="margin-top:16px">
        <a class="btn primary" href="#/arena">Start i øvingsarenaen →</a>
        <a class="btn" href="#/eksamen">Ta en eksamen på tid</a>
        <a class="btn" href="#/flervalg">Flervalg</a>
      </div>
    </div>
    <div class="hero-code" id="herocode">def compress(text):
    result, i = "", 0
    while i &lt; len(text):
        n = 1
        while i + n &lt; len(text) and text[i + n] == text[i]:
            n += 1
        result += (str(n) if n &gt; 1 else "") + text[i]
        i += n
    return result

print(compress("AAAABBBCCDAA"))   # 4A3B2CD2A</div>
  </section>
  <div class="grid cols-4">
    <div class="card stat"><div class="num">${solved}<span class="muted" style="font-size:1rem"> / ${TASKS.length}</span></div><div class="lbl">kodeoppgaver løst</div><div class="bar ok"><span style="width:${pct(solved, TASKS.length)}%"></span></div></div>
    <div class="card stat"><div class="num">${qOk}<span class="muted" style="font-size:1rem"> / ${QUIZ.length}</span></div><div class="lbl">flervalg riktig (${qAns} besvart)</div><div class="bar ok"><span style="width:${pct(qOk, QUIZ.length)}%"></span></div></div>
    <div class="card stat"><div class="num">${EXAMS.length}</div><div class="lbl">eksamenssett (2023–2026)</div><div class="bar"><span style="width:100%"></span></div></div>
    <div class="card stat"><div class="num">${TOPICS.length}</div><div class="lbl">pensumtemaer med teori</div><div class="bar"><span style="width:100%"></span></div></div>
  </div>
  <h2>Pensum</h2>
  <p class="muted small">Klikk på et tema for å se oppgaver innen temaet. Fremdriften teller både kodeoppgaver og flervalg.</p>
  <div class="grid cols-3">${topicStats.map(s => `
    <a class="card topic-card" href="#/arena?tema=${s.t.id}">
      <div class="nr">${String(s.t.nr).padStart(2, "0")} · ${esc(s.t.refs)}</div>
      <h3>${esc(s.t.title)}</h3>
      <div class="meta">${s.n} kodeoppgaver · ${s.nq} flervalg</div>
      <div class="bar ok"><span style="width:${pct(s.done, s.tot)}%"></span></div>
    </a>`).join("")}
  </div>
  <h2>Eksamenssett</h2>
  <div class="grid cols-3">${EXAMS.map(e => {
    const ts = TASKS.filter(t => t.exam === e.id), qs = QUIZ.filter(q => q.exam === e.id);
    return `<a class="card" href="#/eksamen/${e.id}"><span class="tag exam">${e.id}</span> <b>${esc(e.name)}</b><div class="muted small" style="margin-top:6px">${ts.length} kodeoppgaver · ${qs.length} flervalg</div></a>`;
  }).join("")}</div>
  <div class="row" style="margin-top:28px"><span class="spacer"></span><button class="btn ghost small" id="resetall">Nullstill all fremdrift</button></div>`;
  highlight($("#herocode"));
  $("#resetall").onclick = () => {
    if (!confirm("Slette all fremdrift og alle kodeutkast i denne nettleseren?")) return;
    progress = { tasks: {}, quiz: {} }; saveProgress();
    try { Object.keys(localStorage).filter(k => k.startsWith("itgk.code.") || k.startsWith("itgk.exam.")).forEach(k => localStorage.removeItem(k)); } catch (e) {}
    render(); toast("Fremdriften er nullstilt");
  };
}

function pageArena(q) {
  const f = { eksamen: q.eksamen || "", tema: q.tema || "", status: q.status || "", sok: q.sok || "" };
  app().innerHTML = `
    <h1>Øvingsarena</h1>
    <p class="lead">${TASKS.length} programmeringsoppgaver fra tidligere eksamener. Hver oppgave har tester som kjøres i nettleseren, hint og løsningsforslag.</p>
    <div class="filters">
      <div class="row"><span class="lbl">Eksamen</span><div class="chips" id="f-eksamen"></div></div>
      <div class="row"><span class="lbl">Tema</span><div class="chips" id="f-tema"></div></div>
      <div class="row"><span class="lbl">Status</span><div class="chips" id="f-status"></div><span class="spacer"></span><input class="search" id="f-sok" placeholder="Søk i oppgaver …" value="${esc(f.sok)}"></div>
    </div>
    <div class="tasklist" id="tasks"></div>`;
  const chipRow = (el, key, items) => {
    el.innerHTML = [["", "Alle"], ...items].map(([v, l]) => `<button class="chip ${f[key] === v ? "on" : ""}" data-v="${v}">${esc(l)}</button>`).join("");
    el.onclick = e => { const b = e.target.closest(".chip"); if (!b) return; f[key] = b.dataset.v; setQuery(f); draw(); chipRow(el, key, items); };
  };
  chipRow($("#f-eksamen"), "eksamen", [...EXAMS.map(e => [e.id, e.short]), ["Øving", "Øving"]]);
  chipRow($("#f-tema"), "tema", TOPICS.filter(t => TASKS.some(x => x.topics.includes(t.id))).map(t => [t.id, t.title]));
  chipRow($("#f-status"), "status", [["ulost", "Ikke løst"], ["lost", "Løst"]]);
  $("#f-sok").oninput = e => { f.sok = e.target.value; setQuery(f); draw(); };
  function draw() {
    const s = f.sok.toLowerCase();
    const list = TASKS.filter(t => (!f.eksamen || t.exam === f.eksamen) && (!f.tema || t.topics.includes(f.tema)) &&
      (!f.status || (f.status === "lost") === (taskStatus(t.id) === "ok")) &&
      (!s || (t.title + " " + t.desc).toLowerCase().includes(s)));
    $("#tasks").innerHTML = list.length ? list.map(t => `
      <a class="card taskcard" href="#/arena/${t.id}">
        <div class="row" style="gap:6px"><span class="tag exam">${esc(t.exam)}${t.nr ? " · " + esc(t.nr) : ""}</span>${t.points ? `<span class="tag">${t.points} p</span>` : ""}<span class="spacer"></span>${statusBadge(t.id)}</div>
        <h3>${esc(t.title)}</h3>
        <div class="foot">${t.topics.map(x => `<span class="tag">${esc(topicTitle(x))}</span>`).join("")}</div>
      </a>`).join("") : `<div class="empty">Ingen oppgaver passer filteret.</div>`;
  }
  draw();
}

function pageTask(id, q) {
  const t = TASKS.find(x => x.id === id);
  if (!t) { app().innerHTML = `<div class="empty">Fant ikke oppgaven. <a href="#/arena">Tilbake</a></div>`; return; }
  app().classList.add("wide");
  const idx = TASKS.indexOf(t), prev = TASKS[idx - 1], next = TASKS[idx + 1];
  const draftKey = "itgk.code." + t.id;
  const starter = t.starter || "";
  const code = store.get(draftKey, null) ?? starter;
  const fromExam = q.fra ? `#/eksamen/${q.fra}` : null;
  app().innerHTML = `
  <div class="taskview">
    <div class="taskdesc card">
      <div class="crumbs">${fromExam ? `<a href="${fromExam}">← Tilbake til eksamen</a>` : `<a href="#/arena">Øvingsarena</a> / ${esc(t.exam)}`}</div>
      <div class="row" style="gap:6px;margin-bottom:6px"><span class="tag exam">${esc(isExam(t.exam) ? EXAMS.find(e => e.id === t.exam).name : t.exam)}${t.nr ? " · oppgave " + esc(t.nr) : ""}</span>${t.points ? `<span class="tag">${t.points} poeng</span>` : ""}<span id="stbadge">${statusBadge(t.id)}</span></div>
      <h1>${esc(t.title)}</h1>
      <div class="desc">${t.desc}</div>
      <div class="row" style="margin-top:14px">
        ${t.hint ? `<button class="btn" id="hintbtn">💡 Hint</button>` : ""}
        <button class="btn" id="solbtn">Vis løsningsforslag</button>
        <span class="spacer"></span>
        <button class="btn ghost" id="resetbtn" title="Sett koden tilbake til startkoden">↺ Startkode</button>
      </div>
      <div id="hint"></div><div id="sol"></div>
      <h3>Tester (${t.tests.length})</h3>
      <div class="muted small">${t.tests.map(x => `<div><code>${esc(x.desc || x.call)}</code></div>`).join("")}</div>
      <div class="row" style="margin-top:18px">
        ${prev ? `<a class="btn" href="#/arena/${prev.id}">← ${esc(prev.title)}</a>` : ""}<span class="spacer"></span>
        ${next ? `<a class="btn" href="#/arena/${next.id}">${esc(next.title)} →</a>` : ""}
      </div>
    </div>
    <div id="panel"></div>
  </div>`;
  $$("pre", $(".desc")).forEach(highlight);
  let saveT;
  const panel = codePanel($("#panel"), {
    code, tests: t.tests, packages: t.packages, filename: t.id + ".py", height: "460px",
    onChange: v => { clearTimeout(saveT); saveT = setTimeout(() => store.set(draftKey, v), 300); },
    onTested: (passed, total) => {
      const old = progress.tasks[t.id] || {};
      progress.tasks[t.id] = { passed, total, solved: old.solved || passed === total, best: Math.max(old.best || 0, passed / total), last: Date.now() };
      saveProgress(); $("#stbadge").innerHTML = statusBadge(t.id);
      if (passed === total && !old.solved) toast("Bra jobba! Oppgaven er løst 🎉");
    },
  });
  if (t.hint) $("#hintbtn").onclick = () => { $("#hint").innerHTML = `<div class="hintbox">💡 ${esc(t.hint)}</div>`; };
  $("#solbtn").onclick = () => {
    const box = $("#sol");
    if (box.innerHTML) { box.innerHTML = ""; return; }
    box.innerHTML = `<div class="hintbox solution"><div class="row"><b>Løsningsforslag</b><span class="spacer"></span><button class="btn small" id="usesol">Last inn i editoren</button></div><pre></pre><div class="muted small">Prøv selv først – du lærer mest av å slite litt!</div></div>`;
    const pre = $("pre", box); pre.textContent = t.solution; highlight(pre);
    $("#usesol").onclick = () => { if (confirm("Erstatte koden din med løsningsforslaget?")) panel.editor.set(t.solution); };
  };
  $("#resetbtn").onclick = () => { if (confirm("Sette koden tilbake til startkoden? Endringene dine blir borte.")) { panel.editor.set(starter); store.del(draftKey); } };
  Py.start();
}

function pageSandbox(q) {
  app().classList.add("wide");
  const preset = store.get("itgk.sandbox.load", null);
  if (preset) store.del("itgk.sandbox.load");
  const code = preset ? preset.code : store.get("itgk.sandbox", "# Fri kodearena – skriv og kjør hvilken som helst Python-kode.\n# numpy og matplotlib lastes automatisk når du importerer dem.\n\nimport numpy as np\nimport matplotlib.pyplot as plt\n\nx = np.linspace(-2 * np.pi, 2 * np.pi, 200)\nplt.plot(x, np.sin(x), label='sin(x)')\nplt.plot(x, np.cos(x), '--', label='cos(x)')\nplt.legend()\nplt.grid(True)\nplt.show()\n\nnavn = input('Hva heter du? ')\nprint(f'Hei, {navn}!')\n");
  const snippets = TOPICS.flatMap(t => t.examples.map(e => ({ label: `${t.title}: ${e.title}`, code: e.code })));
  app().innerHTML = `
    <div class="row"><h1 style="margin:0">Kodearena</h1><span class="spacer"></span>
      <select class="search" id="snip" style="min-width:280px"><option value="">Last inn et eksempel …</option>${snippets.map((s, i) => `<option value="${i}">${esc(s.label)}</option>`).join("")}</select></div>
    <p class="lead">En fri Python-editor i nettleseren. Bruk den til å teste ut kode fra forelesningene, prøve deg frem med eksamensspørsmål eller kladde. <span class="muted small">Snarveier: Ctrl/Cmd+Enter kjører, Tab rykker inn, Ctrl/Cmd+/ kommenterer.</span></p>
    <div id="panel" class="split"></div>`;
  const panel = codePanel($("#panel"), { code, stdin: preset ? (preset.stdin || "") : "Ada\n", filename: "kladd.py", height: "480px", onChange: v => store.set("itgk.sandbox", v) });
  $("#snip").onchange = e => { const s = snippets[e.target.value]; if (s) { panel.editor.set(s.code); if (/input\(/.test(s.code)) panel.setStdin("Ada\n36\n"); } };
  Py.start();
}
function openInSandbox(code, stdin) { store.set("itgk.sandbox.load", { code, stdin }); location.hash = "#/kodearena"; }

/* ---------- flervalg ---------- */
function normText(s) { return String(s).replace(/\r/g, "").split("\n").map(l => l.trimEnd()).join("\n").trim(); }
function quizCard(qq, opts = {}) {
  const st = progress.quiz[qq.id];
  const inline = qq.kind === "mc" && qq.options.every(o => o.length <= 14 && !o.includes("\n")) && qq.options.length > 3;
  const keyL = "ABCDEFGH";
  let body = "";
  if (qq.kind === "mc") {
    body = `<div class="opts ${inline ? "inline" : ""}">${qq.options.map((o, i) => `<button class="opt" data-i="${i}"><span class="k">${keyL[i]}</span><span>${esc(o)}</span></button>`).join("")}</div>
      ${qq.multi ? `<div class="row" style="margin-top:8px"><span class="muted small">Flere alternativer kan være riktige.</span><span class="spacer"></span><button class="btn small primary" data-a="check">Sjekk svar</button></div>` : ""}`;
  } else {
    body = `${qq.multiline ? `<textarea rows="4" spellcheck="false" placeholder="Skriv utskriften her"></textarea>` : `<input type="text" spellcheck="false" placeholder="Svar">`}
      <div class="row" style="margin-top:8px"><span class="spacer"></span><button class="btn small primary" data-a="check">Sjekk svar</button></div>`;
  }
  const el = document.createElement("div");
  el.className = "card q"; el.dataset.id = qq.id;
  el.innerHTML = `<div class="row" style="gap:6px;margin-bottom:6px"><span class="tag exam">${esc(qq.exam)}</span><span class="tag">${esc(topicTitle(qq.topic))}</span><span class="spacer"></span>${st && !opts.exam ? `<span class="badge ${st.ok ? "ok" : "bad"}">${st.ok ? "✓ riktig" : "✗ feil"} sist</span>` : ""}</div>
    <div class="prompt">${qq.prompt}</div>${qq.code ? `<pre class="code"></pre>` : ""}${body}<div class="fb"></div>`;
  if (qq.code) { const pre = $("pre.code", el); pre.textContent = qq.code; highlight(pre); }
  const sel = new Set();
  const finish = (ok, given) => {
    progress.quiz[qq.id] = { ok, t: Date.now(), given }; saveProgress();
    const runnable = qq.code && !qq.code.startsWith("#") && !/\barr\b/.test(qq.code);
    const right = qq.kind === "mc" ? qq.answer.map(i => keyL[i] + ") " + qq.options[i]).join(", ") : null;
    $(".fb", el).innerHTML = `<div class="feedback ${ok ? "ok" : "bad"}"><b>${ok ? "✓ Riktig!" : "✗ Ikke helt."}</b>
      ${!ok && right ? ` Riktig svar: <code>${esc(right)}</code>` : ""}
      ${!ok && qq.kind === "text" ? `<div>Riktig svar:</div><pre>${esc(qq.answer)}</pre>` : ""}
      ${qq.expl ? `<div style="margin-top:6px">${qq.expl}</div>` : ""}
      ${runnable ? `<div style="margin-top:8px"><button class="btn small" data-a="try">Prøv koden i kodearenaen →</button></div>` : ""}</div>`;
    const tryBtn = $('[data-a="try"]', el);
    if (tryBtn) tryBtn.onclick = () => {
      let c = qq.code;
      if (c.includes(">>> ")) { const [pre, expr] = c.split(">>> "); c = (pre || "") + "try:\n    v = " + expr.trim() + "\n    print(repr(v), type(v).__name__)\nexcept Exception as e:\n    print('ERROR:', type(e).__name__, e)\n"; }
      else if (qq.kind === "text" && !qq.multiline) c = qq.code;
      openInSandbox(c);
    };
    opts.onAnswer && opts.onAnswer(ok);
  };
  if (qq.kind === "mc") {
    $$(".opt", el).forEach(b => b.onclick = () => {
      if (el.dataset.done) return;
      const i = +b.dataset.i;
      if (qq.multi) { sel.has(i) ? sel.delete(i) : sel.add(i); b.classList.toggle("sel"); return; }
      sel.add(i); check();
    });
  }
  const cbtn = $('[data-a="check"]', el); if (cbtn) cbtn.onclick = () => check();
  const inp = $("input, textarea", el);
  if (inp && !qq.multiline) inp.onkeydown = e => { if (e.key === "Enter") check(); };
  function check() {
    if (el.dataset.done) return;
    if (qq.kind === "mc") {
      if (!sel.size) return;
      el.dataset.done = 1;
      const ok = sel.size === qq.answer.length && qq.answer.every(i => sel.has(i));
      $$(".opt", el).forEach(b => { const i = +b.dataset.i; if (qq.answer.includes(i)) b.classList.add("right"); else if (sel.has(i)) b.classList.add("wrong"); });
      finish(ok, [...sel]);
    } else {
      const v = inp.value; if (!v.trim()) return;
      el.dataset.done = 1;
      let ok = normText(v) === normText(qq.answer);
      if (!ok && /^error$/i.test(v.trim()) && qq.answer === "ERROR") ok = true;
      if (!ok && normText(v).replace(/^['"]|['"]$/g, "") === normText(qq.answer)) ok = true;
      inp.disabled = true; cbtn && (cbtn.disabled = true);
      finish(ok, v);
    }
  }
  return el;
}

function pageQuiz(q) {
  const f = { tema: q.tema || "", eksamen: q.eksamen || "", vis: q.vis || "" };
  app().innerHTML = `
    <h1>Flervalg og «hva blir det?»</h1>
    <p class="lead">${QUIZ.length} spørsmål om datatyper, uttrykk, tallrepresentasjon, slicing, skop, unntak og mer – i samme stil som første del av eksamen. Alle svarene er sjekket ved å kjøre koden.</p>
    <div class="filters">
      <div class="row"><span class="lbl">Kilde</span><div class="chips" id="f-eksamen"></div></div>
      <div class="row"><span class="lbl">Tema</span><div class="chips" id="f-tema"></div></div>
      <div class="row"><span class="lbl">Vis</span><div class="chips" id="f-vis"></div><span class="spacer"></span><button class="btn small" id="shuffle">🔀 Stokk</button><button class="btn small ghost" id="resetq">Nullstill svar i utvalget</button></div>
    </div>
    <div class="row small muted" id="qstat" style="margin-bottom:10px"></div>
    <div class="quizlist" id="ql"></div>`;
  const sources = [...EXAMS.map(e => [e.id, e.short]), ["F", "Forelesning"]];
  const chipRow = (el, key, items) => {
    el.innerHTML = [["", "Alle"], ...items].map(([v, l]) => `<button class="chip ${f[key] === v ? "on" : ""}" data-v="${v}">${esc(l)}</button>`).join("");
    el.onclick = e => { const b = e.target.closest(".chip"); if (!b) return; f[key] = b.dataset.v; setQuery(f); chipRow(el, key, items); order = null; draw(); };
  };
  chipRow($("#f-eksamen"), "eksamen", sources);
  chipRow($("#f-tema"), "tema", TOPICS.filter(t => QUIZ.some(x => x.topic === t.id)).map(t => [t.id, t.title]));
  chipRow($("#f-vis"), "vis", [["ubesvart", "Ubesvarte"], ["feil", "Feil sist"]]);
  let order = null;
  const filtered = () => QUIZ.filter(x => (!f.tema || x.topic === f.tema) &&
    (!f.eksamen || (f.eksamen === "F" ? !isExam(x.exam) : x.exam === f.eksamen)) &&
    (!f.vis || (f.vis === "ubesvart" ? !progress.quiz[x.id] : progress.quiz[x.id] && !progress.quiz[x.id].ok)));
  function stat() {
    const l = filtered(); const ans = l.filter(x => progress.quiz[x.id]); const ok = ans.filter(x => progress.quiz[x.id].ok);
    $("#qstat").textContent = `${l.length} spørsmål · ${ans.length} besvart · ${ok.length} riktige`;
  }
  function draw() {
    let l = filtered();
    if (order) l = order.map(id => l.find(x => x.id === id)).filter(Boolean);
    const box = $("#ql"); box.innerHTML = "";
    if (!l.length) box.innerHTML = `<div class="empty">Ingen spørsmål i dette utvalget.</div>`;
    l.forEach(x => box.appendChild(quizCard(x, { onAnswer: stat })));
    stat();
  }
  $("#shuffle").onclick = () => { order = filtered().map(x => x.id).sort(() => Math.random() - .5); draw(); };
  $("#resetq").onclick = () => { filtered().forEach(x => delete progress.quiz[x.id]); saveProgress(); draw(); };
  draw();
}

/* ---------- teori ---------- */
function pageTheory(id) {
  app().innerHTML = `<div class="theory"><nav class="toc" id="toc">${TOPICS.map(t => `<a href="#/teori/${t.id}" data-id="${t.id}">${t.nr}. ${esc(t.title)}</a>`).join("")}<a href="#/jukselapp" style="margin-top:8px">→ Jukselapp</a></nav><div id="th"></div></div>`;
  const t = TOPIC[id] || TOPICS[0];
  $$("#toc a").forEach(a => a.classList.toggle("active", a.dataset.id === t.id));
  const ts = TASKS.filter(x => x.topics.includes(t.id)), qs = QUIZ.filter(x => x.topic === t.id);
  $("#th").innerHTML = `
    <div class="muted small">Tema ${t.nr} · ${esc(t.refs)}</div>
    <h1>${esc(t.title)}</h1>
    <div class="card"><b>Du skal kunne</b><ul class="kan">${t.kan.map(k => `<li>${esc(k)}</li>`).join("")}</ul></div>
    <div class="desc" style="margin-top:16px">${t.html}</div>
    <h2>Eksempler</h2>
    ${t.examples.map((e, i) => `<div class="example"><div class="eh"><b>${esc(e.title)}</b><span class="spacer"></span><button class="btn small" data-ex="${i}">▶ Kjør i kodearenaen</button></div><pre class="ex"></pre></div>`).join("")}
    <h2>Øv på temaet</h2>
    <div class="row">${ts.length ? `<a class="btn primary" href="#/arena?tema=${t.id}">${ts.length} kodeoppgaver →</a>` : ""}${qs.length ? `<a class="btn" href="#/flervalg?tema=${t.id}">${qs.length} flervalg →</a>` : ""}</div>`;
  $$("pre.ex", $("#th")).forEach((p, i) => { p.textContent = t.examples[i].code; highlight(p); });
  $$("pre", $(".desc", $("#th"))).forEach(p => { if (!p.classList.contains("plain")) highlight(p); else highlight(p); });
  $$("[data-ex]", $("#th")).forEach(b => b.onclick = () => { const c = t.examples[+b.dataset.ex].code; openInSandbox(c, /input\(/.test(c) ? "Ada\n36\n" : ""); });
  window.scrollTo(0, 0);
}

function pageCheat() {
  app().innerHTML = `<h1>Jukselapp</h1><p class="lead">Et sammendrag av funksjonene og metodene du trenger mest – omtrent det samme som vedlegget «Useful functions and methods» du får på eksamen.</p><div class="cheat">${CHEAT}</div>`;
}

/* ---------- eksamen på tid ---------- */
function pageExamList() {
  app().innerHTML = `<h1>Eksamen</h1>
    <p class="lead">Ta et helt eksamenssett på tid (4 timer). Flervalgsdelen besvares rett på siden, og kodeoppgavene åpnes i arenaen. Til slutt leverer du og får en poengsum: flervalg gir poeng når de er riktige, og kodeoppgaver gir poeng etter andelen tester som passerer.</p>
    <p class="muted small">Merk: Oppgaver som var bilde- eller dra-og-slipp-baserte er gjort om til skriv-koden-selv-oppgaver eller flervalg, og noen spørsmål fra eksamen er utelatt. Poengsummen her er derfor bare en pekepinn.</p>
    <div class="grid cols-2">${EXAMS.map(e => {
      const ts = TASKS.filter(t => t.exam === e.id), qs = QUIZ.filter(q => q.exam === e.id);
      const st = store.get("itgk.exam." + e.id, null);
      return `<a class="card" href="#/eksamen/${e.id}"><div class="row"><span class="tag exam">${e.id}</span><b>${esc(e.name)}</b><span class="spacer"></span>${st && st.result != null ? `<span class="badge ok">${st.result}%</span>` : st ? `<span class="badge part">pågår</span>` : ""}</div>
        <div class="muted small" style="margin-top:8px">${qs.length} flervalg · ${ts.length} kodeoppgaver (${ts.reduce((a, t) => a + t.points, 0)} poeng)</div></a>`;
    }).join("")}</div>`;
}

let timerInt = null;
function pageExam(id) {
  const e = EXAMS.find(x => x.id === id);
  if (!e) { app().innerHTML = `<div class="empty">Fant ikke eksamenen. <a href="#/eksamen">Tilbake</a></div>`; return; }
  const key = "itgk.exam." + id;
  let st = store.get(key, null);
  const qs = QUIZ.filter(q => q.exam === id), ts = TASKS.filter(t => t.exam === id);
  const qPts = 1;
  const maxPts = qs.length * qPts + ts.reduce((a, t) => a + t.points, 0);
  const DUR = 4 * 3600 * 1000;
  function score() {
    let p = 0;
    qs.forEach(q => { const a = (st && st.quiz || {})[q.id]; if (a && a.ok) p += qPts; });
    ts.forEach(t => { const r = progress.tasks[t.id]; if (r && st && r.last >= st.start) p += t.points * (r.passed / r.total); });
    return p;
  }
  function draw() {
    clearInterval(timerInt);
    if (!st) {
      app().innerHTML = `<div class="crumbs"><a href="#/eksamen">Eksamen</a> / ${esc(e.name)}</div><h1>${esc(e.name)}</h1>
        <div class="card"><p><b>${qs.length}</b> flervalgsspørsmål (1 poeng hver) og <b>${ts.length}</b> kodeoppgaver – til sammen ${Math.round(maxPts)} poeng.</p>
        <p class="muted">Tiden starter når du trykker start, og fortsetter å gå selv om du lukker siden. Kodeoppgaver teller med den siste testkjøringen du gjør <i>etter</i> at eksamen startet. Hjelpemidler som på ekte eksamen: ingen – men jukselappen er lov 😉</p>
        <div class="row"><button class="btn primary" id="start">Start eksamen (4 t)</button><a class="btn" href="#/jukselapp" target="_blank">Åpne jukselapp i ny fane</a></div></div>`;
      $("#start").onclick = () => { st = { start: Date.now(), quiz: {} }; store.set(key, st); draw(); };
      return;
    }
    const done = st.result != null;
    app().innerHTML = `
      <div class="examhead"><div><div class="crumbs" style="margin:0"><a href="#/eksamen">Eksamen</a> / ${esc(e.name)}</div><b>${esc(e.name)}</b></div><span class="spacer"></span>
        ${done ? `<span class="badge ok">Levert</span>` : `<span class="timer" id="timer"></span><button class="btn primary" id="deliver">Lever</button>`}
        <button class="btn ghost small" id="restart">Start på nytt</button></div>
      ${done ? `<div class="card" style="margin-bottom:18px"><div class="row"><div><div class="score-big">${st.result}%</div><div class="muted">${st.points.toFixed(1)} av ${Math.round(maxPts)} poeng · brukte ${Math.round((st.end - st.start) / 60000)} minutter</div></div><span class="spacer"></span><div class="muted small" style="max-width:420px">Grovt anslag på karakter (vanlig NTNU-skala): A ≥ 89, B ≥ 77, C ≥ 65, D ≥ 53, E ≥ 41. Den faktiske grensen settes av sensor.</div></div></div>` : ""}
      ${qs.length ? `<h2>Del 1 – flervalg (${qs.length})</h2><div class="quizlist" id="eq"></div>` : ""}
      <h2>Del 2 – programmering</h2>
      <div class="grid" id="et">${ts.map(t => {
        const r = progress.tasks[t.id]; const valid = r && r.last >= st.start;
        return `<a class="card examitem" href="#/arena/${t.id}?fra=${id}"><span class="tag exam">${esc(t.nr)}</span><b>${esc(t.title)}</b><span class="spacer"></span>${valid ? `<span class="badge ${r.passed === r.total ? "ok" : r.passed ? "part" : "bad"}">${r.passed}/${r.total} tester</span>` : `<span class="muted small">ikke testet</span>`}<span class="pts">${valid ? (t.points * r.passed / r.total).toFixed(1) : "0"} / ${t.points} p</span></a>`;
      }).join("")}</div>`;
    if (qs.length) {
      const box = $("#eq");
      qs.forEach(q => {
        const a = st.quiz[q.id];
        if (a || done) {
          const card = quizCard(q, { exam: true, onAnswer: () => {} });
          // vis tidligere svar (låst)
          card.dataset.done = 1;
          const fb = $(".fb", card);
          if (a) fb.innerHTML = `<div class="feedback ${a.ok ? "ok" : "bad"}"><b>${a.ok ? "✓ Riktig" : "✗ Feil"}</b> – ditt svar: <code>${esc(Array.isArray(a.given) ? a.given.map(i => q.options[i]).join(", ") : a.given)}</code>${!a.ok ? ` · riktig: <code>${esc(q.kind === "mc" ? q.answer.map(i => q.options[i]).join(", ") : q.answer)}</code>` : ""}</div>`;
          else fb.innerHTML = `<div class="feedback bad">Ikke besvart. Riktig: <code>${esc(q.kind === "mc" ? q.answer.map(i => q.options[i]).join(", ") : q.answer)}</code></div>`;
          $$(".opt", card).forEach(b => { b.disabled = true; if (a && Array.isArray(a.given) && a.given.includes(+b.dataset.i)) b.classList.add(a.ok ? "right" : "wrong"); else if (q.answer.includes && q.kind === "mc" && q.answer.includes(+b.dataset.i)) b.classList.add("right"); });
          const inp = $("input, textarea", card); if (inp) { inp.disabled = true; if (a) inp.value = a.given; }
          box.appendChild(card);
        } else {
          // under eksamen: ikke vis fasit før levering
          const orig = quizCard(q, { exam: true, onAnswer: ok => { st.quiz[q.id] = { ok, given: progress.quiz[q.id].given }; store.set(key, st); } });
          const fbObs = new MutationObserver(() => { const fb = $(".fb", orig); if (fb.innerHTML && !fb.dataset.hidden) { fb.dataset.hidden = 1; fb.innerHTML = `<div class="feedback" style="background:var(--panel-2)">Svar registrert. Fasit vises når du leverer.</div>`; const g = (progress.quiz[q.id] || {}).given; $$(".opt", orig).forEach(b => { b.classList.remove("right", "wrong"); if (Array.isArray(g) && g.includes(+b.dataset.i)) b.classList.add("sel"); }); } });
          fbObs.observe($(".fb", orig), { childList: true });
          box.appendChild(orig);
        }
      });
    }
    $("#restart").onclick = () => { if (confirm("Starte denne eksamenen på nytt? Svarene dine i flervalgsdelen slettes.")) { st = null; store.del(key); draw(); } };
    if (!done) {
      const tick = () => {
        const left = st.start + DUR - Date.now(); const el = $("#timer"); if (!el) { clearInterval(timerInt); return; }
        if (left <= 0) { deliver(true); return; }
        const h = Math.floor(left / 3600000), m = Math.floor(left / 60000) % 60, s = Math.floor(left / 1000) % 60;
        el.textContent = `${h}:${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`; el.classList.toggle("low", left < 15 * 60000);
      };
      tick(); timerInt = setInterval(tick, 1000);
      $("#deliver").onclick = () => deliver(false);
    }
  }
  function deliver(auto) {
    if (!auto && !confirm("Levere eksamen? Du kan ikke endre svarene etterpå.")) return;
    st.end = Math.min(Date.now(), st.start + DUR); st.points = score(); st.result = Math.round(100 * st.points / maxPts);
    store.set(key, st); if (auto) toast("Tiden er ute – eksamen er levert."); draw(); window.scrollTo(0, 0);
  }
  draw();
}

/* ---------------- ruter ---------------- */
function render() {
  clearInterval(timerInt);
  const { parts, q } = parseHash();
  const r = parts[0] || "";
  app().classList.remove("wide");
  $$("#nav a").forEach(a => a.classList.toggle("active", a.dataset.r === r || (r === "arena" && a.dataset.r === "arena")));
  $("#nav").classList.remove("open");
  if (r === "") pageHome();
  else if (r === "arena" && parts[1]) pageTask(parts[1], q);
  else if (r === "arena") pageArena(q);
  else if (r === "kodearena") pageSandbox(q);
  else if (r === "flervalg") pageQuiz(q);
  else if (r === "teori") pageTheory(parts[1]);
  else if (r === "jukselapp") pageCheat();
  else if (r === "eksamen" && parts[1]) pageExam(parts[1]);
  else if (r === "eksamen") pageExamList();
  else app().innerHTML = `<div class="empty">Fant ikke siden. <a href="#/">Til forsiden</a></div>`;
  if (!(r === "teori")) window.scrollTo(0, 0);
}
window.addEventListener("hashchange", render);
$("#menubtn").onclick = () => $("#nav").classList.toggle("open");
$("#themebtn").onclick = () => {
  const d = document.documentElement; const t = d.dataset.theme === "dark" ? "light" : "dark";
  d.dataset.theme = t; try { localStorage.setItem("itgk.theme", t); } catch (e) {}
};
render();
// Start Python i bakgrunnen litt etter at siden er lastet, så kodeoppgavene går raskt
setTimeout(() => Py.start(), 1500);
