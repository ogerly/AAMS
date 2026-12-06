# PROJEKT-READ

> **Project-specific instructions for this repository.**
> This file is the **project area** of AAMS: in any repository it holds that project's own instructions. It is referenced from `READ-AGENT.md` and from `AGENTS.md`, and it is **never overwritten by AAMS updates** (unlike `READ-AGENT.md`, which is the AAMS core and may be updated).

---

## Home-Repo-Regel (Dual-Rolle)

This repo is the AAMS home repo: **AAMS wird hier gebaut UND eingesetzt — nicht verwechseln.**

- **Bauen (building):** this repo is the AAMS source. Updates here are development (edit the spec → bump `_contract` → CHANGELOG → push) and are **self-applied** (dogfooding: run our own `on_update` on our own `WORKING/`).
- **Einsetzen (using):** this repo runs on AAMS (`WORKING/`, workpapers, LTM, Guard) since 2026-02-22. `on_session_start` applies. **Kein Self-Bootstrap:** the root files (`AGENTS.md`, `READ-AGENT.md`, `PROJEKT-READ.md`, `.agent.json`) are product files maintained by the builders.
- The `on_first_entry` protocol (whitepaper + Abnahme, init block, first workpaper = system check) applies to **adopting repos** — not retroactively to this repo (already initialized).
- **Ausnahme der 2-Zonen-Regel:** in this repo the product description + status ("What this project is", "Current Status", "Key Files") live in `READ-AGENT.md` — because here the project **is** the product. In adopting repos the project description belongs in `PROJEKT-READ.md`.

---

## Arbeitsregeln für dieses Repo

- **Sprachen:** Deutsch ist die Quelle (README×3, Sites×3: DE zuerst, EN/ZH = vollständige Übersetzungen).
- **GitHub:** `ogerly` (Repo `ogerly/AAMS`). **HuggingFace-Handle: `ogerl`** (≠ `ogerly`!) — Model-Repo `ogerl/AAMS`, Space `ogerl-aams.static.hf.space`.
- **Push:** Token aus `.env` (`GITHUB_API_TOKEN`) — niemals in Doku/Commits; Token in der Ausgabe maskieren.
- **Bilder:** keine statischen Bilder in README/Sites (Ausnahme: `logo_comb.png`, animiertes `aams-flow.gif`, interaktive D3-Struktur). HF-Spaces: explizite `index.html`-Links (keine Directory-Indices); Binärdateien über `raw.githubusercontent.com` (HF verweigert Binary-Push ohne Xet).
- **Secrets:** niemals in Workpapers, Whitepapers, Manifesten oder Doku.
- **AAMS bleibt Spezifikation (N1/D9):** es beschreibt, es erzwingt nichts — „Regelwerk" ist ein Verbotswort. **Sprach-Prinzip (User, 2026-12-06, bindend):** In der **Aussicht** (README×3, Website×3, Whitepapers, SPEC×2, Issues, Foren, E-Mails — alles, was Menschen oder fremde Modelle über AAMS lesen) darf AAMS **in keiner Weise als Regelwerk definiert oder interpretierbar** sein. „Regel/rules/规则" ist dort nur zulässig: (a) in **Verneinung** („kein Regelwerk"), (b) als **Code-/Mechanismus-Bezug** (Prompt-Injektion, Schema-Felder wie `workpaper_rules`, Code-Beispiele), (c) als **Verb** („etwas regeln"). Ansonsten: **Konvention / Vorgabe / Prinzip / Ablauf / Format**. System-intern (Vertrag, READ-AGENT.md, GUIDELINES/, Protokolle) und in der **Historie** (closed/observe Workpapers, LTM, Diary) bleibt das Wort erlaubt — die Historie wird **nie nachträglich umgeschrieben**. Ab jetzt strikt beachten; die Korrektur wird **nicht extern angekündigt**.
- **LTM Track B:** nur das `.venv` im Workspace-Root enthält `chromadb` — niemals `wsl python3` / `python` / System-Python.

## Lokale Anpassungen (Projektzone — bewusst NICHT Teil der Spezifikation)

Die Spezifikation (Vertrag/Schema/SPEC) ist vendor-neutral: sie definiert Muster, keine konkreten Tools oder Provider. Diese lokalen Referenz-Implementierungen gehören hierher, nicht in die Spec:

- **Tool-Erkennungs-Patterns (dieses Repo):** `opencode` → `OPCODE_SESSION_ID` oder `.opencode/`-Dir · `cursor` → `.cursor/rules/` + `CLAUDE.md` · `claude-code` → `CLAUDE.md` im Root · `copilot` → `.github/copilot-instructions.md` · `windsurf` → `.windsurfrules` · `aider` → `.aider.conf.yaml` · `lm-studio` → LM Studio auf `localhost:1234` (OpenAI-kompatibel) · `ollama` → `ollama serve` auf `localhost:11434` · `llama.cpp` → `llama-server`/GGUF · `openai-proxy` → jeder OpenAI-kompatible Endpoint. (Die Spec definiert nur das offene Muster `tool_detection.examples` — diese konkreten Patterns sind die lokale Anpassung dieses Repos.)
- **Skill-Referenz-Implementierungen:** `WORKING/TOOLS/skills/` (Ordner je Tool) = WH-010-Skill-Pattern, lokal — analog zum Guard (`WORKING/TOOLS/aams-guard-opencode.ts`).
