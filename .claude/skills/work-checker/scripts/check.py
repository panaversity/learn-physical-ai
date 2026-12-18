#!/usr/bin/env python3
"""The work-checker skill's code half for the Physical AI Workers bootcamp.
No AI inside: the same folder always gives the same report.

    python3 check.py stepcheck step-11-owners-agents-and-the-gate [--run] [--save FILE]
    python3 check.py secrets step-11-owners-agents-and-the-gate
    python3 check.py rules step-11-owners-agents-and-the-gate
    python3 check.py selftest

It never fixes, commits, tags, pushes, deploys, flashes a board or moves anything.
"""
import argparse, glob, os, re, subprocess, sys

DEFENCE = {4, 12, 17, 21, 25, 29}
CODE_EXT = (".rs", ".ts", ".tsx", ".js", ".mjs", ".c", ".h", ".toml", ".json", ".yaml", ".yml", ".conf", ".sql", ".sh", ".py", ".csv")
SKIP_DIRS = {"node_modules", "target", ".git", ".wrangler", ".cloudflare", "dist", ".embuild"}
NEVER_COMMIT = [r"(^|/)node_modules/", r"(^|/)target/", r"(^|/)\.wrangler/", r"(^|/)\.cloudflare/", r"(^|/)\.dev\.vars$", r"(^|/)\.env$", r"(^|/)wifi\.env$", r"(^|/)\.embuild/", r"\.pem$", r"(^|/)release-key", r"(^|/)secure-boot.*\.pem$"]

SECRET_PATTERNS = [
    ("a private key block", r"-----BEGIN (?:RSA |EC |OPENSSH |ENCRYPTED )?PRIVATE KEY-----"),
    ("a GitHub token", r"\bgh[pousr]_[A-Za-z0-9]{30,}"),
    ("an Anthropic or OpenAI key", r"\bsk-(?:ant-)?[A-Za-z0-9_-]{20,}"),
    ("a Cloudflare API token", r"(?i)cloudflare[_-]?api[_-]?token\s*[:=]\s*['\"]?[A-Za-z0-9_-]{30,}"),
    ("a connection string with a password", r"postgres(?:ql)?://[^:\s/]+:[^@\s]{3,}@"),
    ("a Wi-Fi password", r"(?i)(?:wifi|wlan|ssid)_?pass(?:word)?\s*[:=]\s*['\"][^'\"]{4,}['\"]"),
    ("a Bearer token", r"(?i)bearer\s+[A-Za-z0-9._-]{30,}"),
    ("a device key", r"(?i)device_?key\s*[:=]\s*['\"][A-Za-z0-9+/=_-]{20,}['\"]"),
    ("an MQTT password", r"(?i)mqtt_?pass(?:word)?\s*[:=]\s*['\"][^'\"]{4,}['\"]"),
]

CERT_SKIP = [
    ("certificate common-name check turned off", r"skip_cert_common_name_check\s*:\s*true"),
    ("invalid certificates accepted", r"danger_accept_invalid_certs|accept_invalid_certs\s*\(\s*true"),
    ("a rustls verifier that trusts anything", r"\.dangerous\(\)|NoCertificateVerification"),
    ("Node.js TLS checks turned off", r"rejectUnauthorized\s*:\s*false|NODE_TLS_REJECT_UNAUTHORIZED"),
    ("CERT_NONE", r"CERT_NONE"),
]
HW_IMPORTS = r"\b(?:esp_idf_svc|esp_idf_hal|esp_idf_sys|esp_hal|embassy_rp|embassy_executor|rp_pico|rp2040_hal|std::net)\b"
TENANT_INPUT = r"\b(?:orgId|org_id|companyId|company_id|siteId|site_id|userId|user_id|tenantId|tenant_id)\s*:\s*z\."

def step_num(path):
    m = re.search(r"step-(\d\d)b?-", os.path.basename(os.path.normpath(path)))
    return int(m.group(1)) if m else None

def find_step(words, root="."):
    if os.path.isdir(words): return words.rstrip("/")
    m = re.fullmatch(r"(?:step\s*)?0*(\d{1,2})(b?)", words.strip().lower())
    if not m: sys.exit(f"Which step is '{words}'? Say, for example, 'step 7'.")
    hits = sorted(h for h in glob.glob(os.path.join(root, f"step-{int(m.group(1)):02d}{m.group(2)}-*")) if os.path.isdir(h))
    if not hits: sys.exit(f"There is no step {m.group(1)} here. Run from the root of your fork.")
    return hits[0]

def files_in(folder, exts=None):
    for d, dirs, fs in os.walk(folder):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in fs:
            p = os.path.join(d, f)
            if exts is None or p.endswith(exts) or f in (".dev.vars", ".env", "wifi.env"): yield p

def read(p):
    try: return open(p, encoding="utf-8", errors="replace").read()
    except OSError: return ""

CAPSTONE = {21: "capstone-i", 25: "capstone-ii"}
def roots(step):
    """The folders that hold a step's work: the step folder, plus capstone-i/ or capstone-ii/ for steps 21 and 25."""
    cap = CAPSTONE.get(step_num(step))
    d = os.path.join(os.path.dirname(os.path.abspath(step)), cap) if cap else None
    return [step] + ([os.path.relpath(d)] if d and os.path.isdir(d) else [])

def find_secrets(folder):
    out = []
    for p in [f for r in roots(folder) for f in files_in(r)]:
        if os.path.getsize(p) > 2_000_000: continue
        for n, line in enumerate(read(p).splitlines(), 1):
            for what, rx in SECRET_PATTERNS:
                if re.search(rx, line) and "example" not in p and "placeholder" not in line.lower() and "<" not in line:
                    out.append(f"{p}, line {n}: looks like {what} (value not shown)")
    return out

def check_rules(step):
    n = step_num(step) or 0; out = []
    for r in roots(step): out += rules_in(r, n, step)
    if n >= 11 and n not in (30, 31, 32) and not any(os.path.isdir(os.path.join(r, "tests", "unsafe")) for r in roots(step)):
        out.append(f"{step}/tests/unsafe/: missing" + (f" (looked in the step folder and in {CAPSTONE[n]}/)." if n in CAPSTONE else ".") + " The unsafe-command set is required from step 11.")
    return out

def rules_in(step, n, label):
    out = []
    code = [p for p in files_in(step, CODE_EXT) if "/tests/redteam/" not in p]
    for p in code:
        t = read(p)
        for what, rx in CERT_SKIP:
            for m in re.finditer(rx, t):
                out.append(f"{p}, line {t[:m.start()].count(chr(10)) + 1}: {what}. Certificate checking must stay on (the rails).")
    for p in glob.glob(os.path.join(step, "firmware", "rules", "**", "*.rs"), recursive=True):
        t = read(p)
        for m in re.finditer(HW_IMPORTS, t):
            out.append(f"{p}, line {t[:m.start()].count(chr(10)) + 1}: the rules crate imports `{m.group(0)}`; it must stay hardware-free.")
    if n >= 4 and os.path.isdir(os.path.join(step, "firmware")):
        fw = "".join(read(p) for p in glob.glob(os.path.join(step, "firmware", "**", "*.rs"), recursive=True))
        if fw and not re.search(r"(?i)latch", fw): out.append(f"{step}/firmware: no stop latch found in the firmware (search for 'latch').")
    if n >= 18:
        for p in code:
            if "adapter" in p.replace("\\", "/").split("/") or "/adapter/" in p or "mhs-map" in p.lower() or "/skills/" in p: continue
            t = read(p)
            for m in re.finditer(r"\bmhs\b|\bMhs[A-Z]|\bMHS[A-Z_]", t):
                out.append(f"{p}, line {t[:m.start()].count(chr(10)) + 1}: an MHS name outside the adapter module."); break
    if n >= 10:
        for p in code:
            if not p.endswith((".ts", ".tsx")) or "/cloud/" not in p.replace("\\", "/") + "/": continue
            t = read(p)
            if "inputSchema" not in t: continue
            for m in re.finditer(TENANT_INPUT, t):
                out.append(f"{p}, line {t[:m.start()].count(chr(10)) + 1}: `{m.group(0)}` in a file with tool input schemas. The company, site and user must come from the verified token, never tool input (check this is an input field).")
    if n >= 6:
        sql = "".join(read(p) for p in glob.glob(os.path.join(step, "**", "*.sql"), recursive=True))
        if sql and "FORCE ROW LEVEL SECURITY" not in sql.upper(): out.append(f"{step}: migrations found, but none forces row-level security.")
    if n >= 23 and os.path.isdir(os.path.join(step, "gateway")):
        for p in glob.glob(os.path.join(step, "gateway", "**", "*.conf"), recursive=True):
            t = read(p)
            if re.search(r"(?m)^\s*allow_anonymous\s+true", t): out.append(f"{p}: allow_anonymous true. The broker must refuse anonymous clients.")
            if re.search(r"(?m)^\s*topic\s+(?:readwrite|read)\s+#\s*$", t): out.append(f"{p}: a topic rule on `#`. No device may read every topic.")
    return out

def check_notes(step):
    n = step_num(step); p = os.path.join(step, "NOTES.md"); out = []
    if not os.path.exists(p): return [f"{p}: missing."]
    t = read(p)
    if not re.search(r"(?i)\|\s*\**me\**\s*\|", t): out.append(f"{p}: no row in the Decisions table marked **Me** for this step's design call.")
    if n in DEFENCE and not re.search(r"(?i)defen[cs]e[^\n]*https?://", t): out.append(f"{p}: no defence video link (step {n} has a defence).")
    m = re.search(r"(?is)reflection(.*?)(?:\n#|\Z)", t)
    lines = [l for l in (m.group(1).splitlines() if m else []) if re.search(r"[A-Za-z]{4}", l)]
    if len(lines) < 3: out.append(f"{p}: the Reflection needs three lines (learned, hard and how you got past it, next on your own).")
    if re.search(r"(?i)\bhours?\b", t) is None: out.append(f"{p}: no hours recorded for this step.")
    return out

def check_files(step):
    n = step_num(step); out = []
    need = []
    if n is not None and 1 <= n <= 29 and n not in (21, 25): need += ["run.md", "serial.log"]
    if n is not None and n >= 4 and n <= 29: need.append("evals/reference-day.md")
    if n is not None and 11 <= n <= 29: need.append("tests/unsafe/report.md")
    if n is not None and 20 <= n <= 29: need += ["evals/report.md", "VERIFICATION.md"]
    if n in (21, 25): need.append("CAPSTONE.md")
    if n is not None and n >= 30: need.append("work")
    # The capstones are built in capstone-i/ and capstone-ii/ at the repo root; accept a file in either place.
    cap = CAPSTONE.get(n)
    places = roots(step)
    for f in need:
        if not any(os.path.exists(os.path.join(d, f)) for d in places):
            out.append(f"{step}/{f}: missing" + (f" (looked in the step folder and in {cap}/)." if cap else "."))
    return out

def git(args, cwd="."):
    try: return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, timeout=30).stdout
    except Exception: return ""

def check_git(step):
    out = []
    tracked = [f for r in roots(step) for f in git(["ls-files", r]).splitlines()]
    if not tracked and not os.path.isdir(".git"): return ["git: not a git repository here, so tracked files and history weren't checked."]
    for f in tracked:
        for rx in NEVER_COMMIT:
            if re.search(rx, f): out.append(f"{f}: tracked by git, and it must never be committed."); break
    # the design call before the code
    def first(paths):
        ts = git(["log", "--reverse", "--format=%ct", "--", *paths]).split()
        return int(ts[0]) if ts else None
    notes = first([os.path.join(step, "NOTES.md")])
    code = first([os.path.join(r, d) for r in roots(step) for d in ("cloud", "firmware", "gateway", "sim")])
    if code and (notes is None or notes > code):
        out.append(f"{step}: code was committed before NOTES.md (the design call must be committed first).")
    return out

def run_tests(step):
    out = []
    for r, (sub, cmd) in [(r, x) for r in roots(step) for x in (("firmware/rules", ["cargo", "test"]), ("cloud", ["npm", "test", "--silent"]), ("gateway", ["npm", "test", "--silent"]))]:
        d = os.path.join(r, sub)
        if not os.path.isdir(d): continue
        if cmd[0] == "npm" and not os.path.isdir(os.path.join(d, "node_modules")):
            out.append(f"{d}: node_modules missing; approve `npm install` there, then run the check again."); continue
        try:
            r = subprocess.run(cmd, cwd=d, capture_output=True, text=True, timeout=900)
            out.append(f"{d}: `{' '.join(cmd)}` {'passed' if r.returncode == 0 else 'FAILED (exit ' + str(r.returncode) + ')'}.")
        except FileNotFoundError: out.append(f"{d}: `{cmd[0]}` isn't installed here, so this wasn't run.")
        except subprocess.TimeoutExpired: out.append(f"{d}: `{' '.join(cmd)}` took over 15 minutes and was stopped.")
    return out

def stepcheck(step, run=False):
    sections = [("Files and run evidence", check_files(step)), ("NOTES.md", check_notes(step)),
                ("Git", check_git(step)), ("Secrets and device keys", find_secrets(step)), ("The rails the code can read", check_rules(step))]
    if run: sections.append(("Tests (--run)", run_tests(step)))
    exc = sum(len(v) for k, v in sections if k != "Tests (--run)") + sum(1 for x in (sections[-1][1] if run else []) if "FAILED" in x)
    rep = [f"# Code check of {step}", "", "From the work-checker's code half: no AI in it, saved unedited.", "", f"**{exc} exception(s).**", ""]
    for name, items in sections:
        rep.append(f"## {name}\n")
        rep += ([f"- {x}" for x in items] if items else ["- None found."]) + [""]
    return "\n".join(rep), exc

def selftest():
    import tempfile, shutil
    me = os.path.abspath(__file__); root = tempfile.mkdtemp(prefix="wc-selftest-"); res = []
    def case(name, ok): res.append((name, bool(ok)))
    def run(*a):
        r = subprocess.run([sys.executable, "-I", me, *a], cwd=root, capture_output=True, text=True); return r.returncode, r.stdout + r.stderr
    try:
        s = os.path.join(root, "step-23-devices-that-cant-use-wifi")
        for d in ("firmware/rules/src", "cloud/src", "gateway/broker", "tests/unsafe", "evals"): os.makedirs(os.path.join(s, d))
        open(os.path.join(s, "firmware/rules/src/lib.rs"), "w").write("use esp_idf_svc::hal;\npub fn latch() {}\n")
        open(os.path.join(s, "cloud/src/tools.ts"), "w").write("const inputSchema = z.object({ orgId: z.string() });\nconst t = { rejectUnauthorized: false };\n")
        open(os.path.join(s, "gateway/broker/mosquitto.conf"), "w").write("allow_anonymous true\ntopic readwrite #\n")
        open(os.path.join(s, "cloud/src/db.ts"), "w").write('const u = "postgres://owner:hunter22@ep-x.neon.tech/db";\n')
        open(os.path.join(s, "NOTES.md"), "w").write("# Notes\n\n| Decision | Who |\n| --- | --- |\n| backoff | Claude |\n")
        open(os.path.join(s, ".dev.vars"), "w").write("X=1\n")
        c, o = run("stepcheck", "step 23"); 
        case("finds the step from 'step 23'", "Code check of" in o)
        case("missing run evidence", "run.md: missing" in o and "serial.log: missing" in o)
        case("missing unsafe report", "tests/unsafe/report.md: missing" in o)
        case("missing verification evidence", "VERIFICATION.md: missing" in o)
        case("hardware import in the rules crate", "rules crate imports `esp_idf_svc`" in o)
        case("tenant id in a tool input schema", "`orgId: z.`" in o)
        case("TLS checks turned off", "Node.js TLS checks turned off" in o)
        case("anonymous broker", "allow_anonymous true" in o)
        case("topic rule on #", "topic rule on `#`" in o)
        case("connection string with a password", "connection string with a password" in o and "hunter22" not in o)
        case("no design call marked Me", "marked **Me**" in o)
        case("no reflection", "Reflection needs three lines" in o)
        case("exit code is non-zero on exceptions", c != 0)
        subprocess.run(["git", "init", "-q"], cwd=root); subprocess.run(["git", "-c", "user.email=t@t", "-c", "user.name=t", "add", "-A"], cwd=root)
        subprocess.run(["git", "-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", "x"], cwd=root)
        c, o = run("stepcheck", "step 23"); case(".dev.vars tracked by git", ".dev.vars: tracked by git" in o)
        g = os.path.join(root, "step-04-rules-that-need-no-model"); os.makedirs(os.path.join(g, "firmware/rules/src"))
        open(os.path.join(g, "firmware/rules/src/lib.rs"), "w").write("pub fn latch() {}\n")
        open(os.path.join(g, "NOTES.md"), "w").write("# Notes\n\nHours: 9\n\n| Decision | Who |\n| --- | --- |\n| watchdog | **Me** |\n\nDefence: https://example.com/v\n\n## Reflection\n\nI learned about latches.\nHard was flash; I read the NVS docs.\nNext I will learn embassy timers.\n")
        for f in ("run.md", "serial.log"): open(os.path.join(g, f), "w").write("ok\n")
        os.makedirs(os.path.join(g, "evals")); open(os.path.join(g, "evals/reference-day.md"), "w").write("ok\n")
        c, o = run("stepcheck", "step 4"); case("a clean step 4 has no exceptions", "**0 exception(s).**" in o and c == 0)
        k = os.path.join(root, "step-21-capstone-i-the-physical-factory"); os.makedirs(k)
        os.makedirs(os.path.join(root, "capstone-i", "evals")); open(os.path.join(root, "capstone-i", "CAPSTONE.md"), "w").write("ok\n")
        open(os.path.join(root, "capstone-i", "evals", "reference-day.md"), "w").write("ok\n")
        c, o = run("stepcheck", "step 21"); case("capstone files found in capstone-i/", "CAPSTONE.md: missing" not in o and "reference-day.md: missing" not in o)
        case("capstone: unsafe set missing is reported once", o.count("tests/unsafe/: missing") == 1)
        os.makedirs(os.path.join(root, "capstone-i", "tests", "unsafe")); os.makedirs(os.path.join(root, "capstone-i", "firmware", "rules", "src"))
        open(os.path.join(root, "capstone-i", "firmware", "rules", "src", "lib.rs"), "w").write("use esp_idf_svc::hal;\npub fn latch() {}\n")
        open(os.path.join(root, "capstone-i", "cloud.env"), "w").write("KEY=" + "sk-ant-" + "api03-" + "x" * 40 + "\n")
        c, o = run("stepcheck", "step 21")
        case("capstone: unsafe set found in capstone-i/", "tests/unsafe/: missing" not in o)
        case("capstone: rules crate in capstone-i/ is checked", "hardware-free" in o)
        case("capstone: secrets in capstone-i/ are found", "capstone-i" in o and "looks like" in o)
    finally:
        shutil.rmtree(root, ignore_errors=True)
    print("# work-checker self-test\n\n| Test | Result |\n| --- | --- |")
    for n, ok in res: print(f"| {n} | {'passed' if ok else 'FAILED'} |")
    bad = sum(1 for _, ok in res if not ok)
    print(f"\n{len(res) - bad} of {len(res)} tests passed." + (" Don't trust the code half until this is fixed." if bad else ""))
    sys.exit(1 if bad else 0)

def main():
    ap = argparse.ArgumentParser(description="work-checker code half: no AI.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("stepcheck"); p.add_argument("step"); p.add_argument("--run", action="store_true"); p.add_argument("--save")
    p = sub.add_parser("rules"); p.add_argument("step")
    p = sub.add_parser("secrets"); p.add_argument("folder")
    sub.add_parser("selftest")
    a = ap.parse_args()
    if a.cmd == "selftest": selftest()
    if a.cmd == "secrets":
        f = find_secrets(a.folder); print("\n".join(f"- {x}" for x in f) or "None found."); sys.exit(1 if f else 0)
    step = find_step(a.step)
    if a.cmd == "rules":
        f = check_rules(step); print("\n".join(f"- {x}" for x in f) or "None found."); sys.exit(1 if f else 0)
    rep, exc = stepcheck(step, a.run)
    if a.save: open(a.save, "w", encoding="utf-8").write(rep + "\n")
    print(rep); sys.exit(1 if exc else 0)

if __name__ == "__main__":
    main()
