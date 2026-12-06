#!/usr/bin/env python3
"""AAMS Self-Check — validates the AAMS repo against its own schema (2 profiles, D5).

Checks:
  1.  JSON syntax (.agent.json, reference/AGENT.json, reference/AGENT_SCHEMA.json)
  2.  Profile validation: root .agent.json → $defs.minimal · reference/AGENT.json → $defs.full
  3.  Version consistency: both manifests carry the same _contract
  4.  Referenced files (full variant) — WARN only if missing
  5.  workpaper_path placeholders ({date}, {agent})
  6.  skills.capabilities ⊆ reference/registry/capabilities.md
  7.  workspace.root + workspace.structure paths exist (both variants)
  8.  Open workpapers (informational)
  9.  Git working tree (informational)
  10. reference/SPEC.md + AGENT_SCHEMA.json still contain the documented guard terms

Run from anywhere: the project root is resolved relative to this file (WORKING/TOOLS/).
"""
import json, pathlib, re, subprocess, sys

try:
    from jsonschema import Draft202012Validator
except ImportError:
    print("  [FAIL] jsonschema not installed — pip install jsonschema")
    sys.exit(1)

ok = True
warns = 0
root = pathlib.Path(__file__).resolve().parents[2]
if not (root / ".agent.json").exists():
    print(f"  [FAIL] cannot resolve project root at {root} (missing .agent.json)")
    sys.exit(1)

def check(label, passed, detail="", warn_only=False):
    global ok, warns
    suffix = f"  {detail}" if detail else ""
    if passed:
        print(f"  [OK  ] {label}{suffix}")
    elif warn_only:
        warns += 1
        print(f"  [WARN] {label}{suffix}")
    else:
        ok = False
        print(f"  [FAIL] {label}{suffix}")

# ── 1. JSON syntax ──────────────────────────────────────────────────────────
docs = {}
for rel in [".agent.json", "reference/AGENT.json", "reference/AGENT_SCHEMA.json"]:
    try:
        docs[rel] = json.load(open(root / rel, encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        check(f"JSON syntax: {rel}", False, str(e))
        sys.exit(1)
check("JSON syntax (.agent.json + reference/AGENT.json + reference/AGENT_SCHEMA.json)", True)

schema, minimal_doc, full_doc = (docs["reference/AGENT_SCHEMA.json"], docs[".agent.json"], docs["reference/AGENT.json"])
defs = schema.get("$defs", {})

# ── 2. Profile validation (D5: 2 profiles of the same version) ──────────────
if "minimal" not in defs or "full" not in defs:
    check("Schema has 2 profiles ($defs.minimal + $defs.full)", False)
else:
    e_min = list(Draft202012Validator(defs["minimal"]).iter_errors(minimal_doc))
    e_full = list(Draft202012Validator(defs["full"]).iter_errors(full_doc))
    check("root .agent.json validates against profile 'minimal'", not e_min,
          "0 errors" if not e_min else "; ".join(e.message[:80] for e in e_min[:3]))
    check("reference/AGENT.json validates against profile 'full'", not e_full,
          "0 errors" if not e_full else "; ".join(e.message[:80] for e in e_full[:3]))

# ── 3. Version consistency ──────────────────────────────────────────────────
vc, vf = minimal_doc.get("_contract"), full_doc.get("_contract")
check("Both manifests carry the same _contract", bool(vc) and vc == vf, f"{vc} vs {vf}")

# ── 4. Referenced files (full variant) — WARN only ─────────────────────────
ws = full_doc.get("workspace", {})
wr = ws.get("workpaper_rules", {})
refs = {
    "workspace.entry_point": ws.get("entry_point", ""),
    "workpaper_rules.template_file": wr.get("template_file", ""),
    "workpaper_rules.template_file_quick": wr.get("template_file_quick", ""),
    "runtime.system_prompt_file": full_doc.get("runtime", {}).get("system_prompt_file", ""),
}
for key, val in refs.items():
    if val:
        p = root / val.replace("./", "")
        check(f"Referenced file exists: {val} ({key})", p.exists(), warn_only=not p.exists())

# ── 5. workpaper_path placeholders ──────────────────────────────────────────
wp_path = full_doc.get("session", {}).get("workpaper_path", "")
check("session.workpaper_path contains {date} and {agent}",
      "{date}" in wp_path and "{agent}" in wp_path, wp_path)

# ── 6. capabilities ⊆ registry ──────────────────────────────────────────────
reg = root / "reference" / "registry" / "capabilities.md"
if reg.exists():
    registry_ids = set(re.findall(r"`(\w+)`", reg.read_text(encoding="utf-8")))
    caps = full_doc.get("skills", {}).get("capabilities", [])
    unknown = [c for c in caps if c not in registry_ids]
    check("skills.capabilities all in reference/registry/capabilities.md", not unknown,
          f"unknown: {unknown}" if unknown else f"{len(caps)} capabilities matched")
else:
    check("reference/registry/capabilities.md exists", False)

# ── 7. workspace root + structure paths (both variants) ─────────────────────
for name, doc in [(".agent.json (minimal)", minimal_doc), ("reference/AGENT.json (full)", full_doc)]:
    w = doc.get("workspace", {})
    wr_ = w.get("root", "")
    check(f"workspace.root exists — {name} ({wr_})",
          bool(wr_) and (root / wr_.replace("./", "")).exists())
    for role, path in w.get("structure", {}).items():
        if not role.startswith("_") and isinstance(path, str):
            p = root / path.replace("./", "")
            check(f"structure.{role} exists — {name} ({path})", p.exists(), warn_only=not p.exists())

# ── 8. Open workpapers (informational) ──────────────────────────────────────
wp_dir = root / "WORKING" / "WORKPAPER"
open_wps = sorted(f.name for f in wp_dir.glob("*.md") if f.name != "INDEX.md")
print(f"  [INFO] Open workpapers: {len(open_wps)} — {open_wps}")

# ── 9. Git working tree (informational) ─────────────────────────────────────
r = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True, cwd=root)
dirty = [l for l in r.stdout.splitlines() if l.strip()]
check("Git working tree is clean", not dirty,
      f"{len(dirty)} modified" if dirty else "clean", warn_only=True)

# ── 10. SPEC.md / schema cross-refs ─────────────────────────────────────────
terms = ["restricted_write", "notify_developer", "load_last_n_only",
         "read_project_analysis", "file_exists", "fallback_providers",
         "project_analysis_path"]
spec = (root / "reference" / "SPEC.md").read_text(encoding="utf-8")
missing = [t for t in terms if t not in spec]
check("reference/SPEC.md documents guard terms", not missing,
      f"missing: {missing}" if missing else f"{len(terms)} terms")
schema_raw = (root / "reference" / "AGENT_SCHEMA.json").read_text(encoding="utf-8")
missing = [t for t in terms if t not in schema_raw]
check("reference/AGENT_SCHEMA.json contains guard terms", not missing,
      f"missing: {missing}" if missing else f"{len(terms)} terms")

# ── Result ──────────────────────────────────────────────────────────────────
print()
print("══════════════════════════════════════════════")
print("RESULT:", "✅ ALL CHECKS PASSED" if ok else "❌ ISSUES FOUND",
      f"({warns} warn)" if warns else "")
print("══════════════════════════════════════════════")
sys.exit(0 if ok else 1)
