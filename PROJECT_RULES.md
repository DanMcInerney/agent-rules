# Project-Specific `AGENTS.md` Authoring Guide

*Operational meta-rules for coding agents and maintainers authoring, stress-testing, and pruning repository-specific instructions alongside the 10-law universal [`UNIVERSAL_RULES.md`](UNIVERSAL_RULES.md). For a repeatable audit workflow, install or invoke [`skills/project-rules/SKILL.md`](skills/project-rules/SKILL.md).*

## 1. Two-Tier Split, Unhobbling Filter & Budgets

- **Two-tier separation:** Universal engineering laws live once in [`UNIVERSAL_RULES.md`](UNIVERSAL_RULES.md) (27 spaced lines), loaded passively via user-global config, code-scoped rules (`src/AGENTS.md` or `.claude/rules/`), or the top of root `AGENTS.md`. A repository's project section holds only local truths specific to that codebase; never restate universal laws.

- **10-second discovery filter:** Cut anything a frontier agent finds in under 10 seconds via directory listing, `--help`, or reading one manifest. Auto-generated `/init` summaries degrade accuracy (`-2–3%`) and inflate cost (`>20%`, `arXiv:2602.11988`).

- **Unhobbling filter:** Prescribe *boundaries, architectural taste, operational blast-radius limits, and domain anti-goals* — never *how* the model should reason, debug, or step through workflows (forced rituals and reviewer scaffolds add `+23–89%` cost without accuracy gains — Lance Martin; minimalist harnesses save `~49%` cost and gain `+5.1 pts` — `arXiv:2612.02442`). Avoid blanket implementation bans (such as banning single boolean latches, rejecting injected default clocks, or closing intentional open telemetry) that trigger false positives on literal models.

- **Hard budgets & single source:** Keep project-specific root rules to **60–120 lines** — staying **under 150 lines** combined when universal laws are inlined (hard ceiling **`<200` lines**, inside the ~150–200 discrete instruction ceiling, `arXiv:2507.11538`). Keep root `AGENTS.md` as the vendor-neutral source of truth; tool-specific files (e.g., `CLAUDE.md`) import `@AGENTS.md` and keep only tool-specific hooks or overrides.

## 2. Placement Matrix (What Goes Where)

| Surface | Load Mode & Budget | Put Here | Keep Out |
| :--- | :--- | :--- | :--- |
| **User-global config** (`~/.codex/AGENTS.md`, `~/.claude/CLAUDE.md`, `~/.gemini/GEMINI.md`) | Always loaded on one machine; **`<40` lines** | Personal universal laws ([`UNIVERSAL_RULES.md`](UNIVERSAL_RULES.md)) when you want every repo's root `AGENTS.md` to stay 100% project-specific. | Team-required repo contracts (teammates and CI agents won't inherit your home dir). |
| **Root `AGENTS.md`** | Always loaded (incl. subagents); **60–120 lines** project section (`<200` combined) | Exact build/test commands + flags, **Always / Ask First / Never** blast-radius boundaries, 5–10 non-obvious project invariants + *why*, named dual-scope boundaries, compressed pointer map (plus [`UNIVERSAL_RULES.md`](UNIVERSAL_RULES.md) when teams need one cross-tool file). | Style/lint rules, procedural "how-to-think" scripts, directory trees, symbol tables. |
| **Nested `AGENTS.md` / path-scoped globs** (`src/AGENTS.md`, `.claude/rules/`, `.cursor/rules/`) | Nearest directory or matching glob; **`<80` lines** | [`UNIVERSAL_RULES.md`](UNIVERSAL_RULES.md) for code/test subtrees (0 tokens on docs/research turns, 100% passive hit rate on code edits), subpackage commands, local schema/framework quirks, subtree boundaries. | Duplicated root commands or global operational policy. |
| **Skills (`.agents/skills/<name>/SKILL.md`)** | 3-tier progressive disclosure; **`<500` lines**, 2–3 modules, pushy 3rd-person trigger | Repeatable vertical workflows (migrations, releases, harness authoring) plus deterministic `scripts/` and on-demand `references/`. | Always-needed horizontal invariants (on-demand skills/pointers face ~56% skip rates). |
| **Linked `docs/` (`DESIGN.md`, `docs/solutions/`)** | Loaded on demand via pointer map | Current-state architecture, schemas, and durable solved-incident playbooks. | Horizontal coding invariants, changelogs, roadmaps, or stale copied code tables. |
| **Deterministic Sensors** (linters, hooks, CI tests) | Automatic; **0 prompt tokens** | Formatting, import/layer DAG bans, package-manager enforcement, cross-language enum/schema parity — with exact remediation in failure output. | Judgment-only trade-offs or external operational policy. |

**Skill hygiene:** Keep frontmatter triggers crisp (~50–100 tokens, 3rd-person *when* to invoke) and treat every third-party skill as untrusted executable code — audit source, pin versions, and run inside sandbox boundaries.

## 3. Seven-Step Codebase Audit Protocol

Never ship raw `/init` output. Inspect primary files, manifests, CI workflows, and git history directly, then execute these seven steps:

1. **Executable command & test surface:** Extract copy-pasteable install, fast targeted test, full test, lint, typecheck, and CLI commands with exact non-obvious flags, required wrappers, concurrency/temp-directory traps, and offline-vs-live splits.

2. **Blast radius, billing, safety & untouchable seams:** Audit secret storage, billed APIs/tests, deploy/migration scripts, and generated/vendored directories; emit an explicit **Always / Ask First / Never** block.

3. **Layer DAG & isolation boundaries:** Document the concrete one-way dependency graph, pure/standalone cores, narrow interface waists, and non-obvious cross-layer bans — linking the architecture test enforcing them.

4. **Canonical pipelines, state owners & named dual-scope boundaries:** Document single write/log owners and shared canonical paths, **and explicitly name superficially similar concepts that must stay distinct** (e.g., full-snapshot hash vs. clock-free semantic key; coarse contract epoch vs. per-step epoch) so literal readings of "one source of truth" never merge distinct scopes.

5. **Domain thesis & explicit anti-goals:** State a one-sentence system goal followed by explicit anti-goals (what the system refuses to do) to block helpful-looking abstractions that betray the architecture.

6. **Git history, agent chat & failure-mode mining (Sensor-First Decision Gate):** Inspect recent bug-fix commits, reverts, and hardening PRs — or invoke [`skills/project-rules/SKILL.md`](skills/project-rules/SKILL.md) to mine historical coding-agent chats across Antigravity, Codex, Claude Code, and other local agents — before writing prose:
   - *Mechanically checkable?* Add a linter, hook, or CI contract/architecture test whose error states the violated invariant and fix — add **zero** prose.
   - *Judgment-only or external operational hazard?* Add one terse bullet naming the rule and its failure mode.

7. **Compressed pointer map:** End with one line per deep doc or local skill (`relative/path — exact trigger for opening`), zero blind paths, and zero pasted code snippets.

**Seam-specific invariants (opt-in only):** Detailed micro-invariants — such as hot-reload type-identity migration and full-cycle memory+disk rollback, async actuation/settling barriers, or numerical saturation and `N=1→N>1` scaling regimes — belong in a project's `AGENTS.md` *only* when that repository actually owns those seams. Never copy another project's scar tissue into unrelated codebases.

## 4. Authoring & Wording Rules

- **Outcome-oriented + brief *why*:** Write direct imperatives stating the required invariant and its failure mode (`arXiv:2611.04367`, `arXiv:2608.11095`). Rationale improves compliance and tells future maintainers exactly when a rule is obsolete.

- **Zero volatile inventories:** Never hardcode test timings, file/component counts, directory trees, or hand-copied API/flag tables; derive catalogs from live code.

- **Zero shouting, fluff, or lint leakage:** Omit ALL-CAPS emphasis (`CRITICAL`, `MUST`, `NEVER`), persona preambles, conditional-heavy prose trees, procedural thinking checklists, formatting/style prose (use formatters/linters), and restatements of universal laws.

- **Pin only misleading defaults:** State stack versions or tool variants only where defaults mislead (e.g., `uv run` over `pip`, `pnpm` over `npm`, post-cutoff framework APIs).

## 5. Lifecycle Governance: Stress-Testing, Ratcheting & Pruning

- **Line-by-line deletion test:** Before merging any `AGENTS.md` edit, ask of every bullet: *"If I delete this line, would a frontier agent actually make a mistake?"* Cut every line that fails.

- **Blind stress-test gate:** Before shipping major `AGENTS.md` additions, run a blind subagent (or fresh-session) review of real repository code using only the proposed rules; prune or soften any clause that produces pedantic churn or false positives against intentional architecture.

- **2-strikes Guides → Sensors ratchet:** On the second violation of a prose rule, stop intensifying wording — promote it into a deterministic linter, hook, or CI test with remediation output, then delete the prose bullet.

- **Post-refactor freshness rule:** Audit `AGENTS.md` during every major subsystem or architectural refactor PR, adding a mechanical sensor or updating/pruning affected rules in the same PR.

- **Automated CI drift checks:** Enforce combined line/word budget (`<200` lines), existence of every relative link, command validity against manifests/`--help`, zero absolute local paths, and zero references to retired tools or deleted modules.

- **Targeted pruning over bulldozing:** Audit bullets after major refactors using their *why* clauses and delete obsolete constraints surgically rather than rewriting from scratch (wholesale rewrites rebound — `arXiv:2608.11095`); validate expensive rules or skills with small with-vs-without evals.

## 6. Minimal Project-Specific Skeleton

Use as your repository's root `AGENTS.md` (or place directly below [`UNIVERSAL_RULES.md`](UNIVERSAL_RULES.md) when inlining both) and fill with verified facts from Section 3:

````markdown
## Project Rules — <Repo Name>

**Goal:** <One-sentence system purpose.>
**Anti-goals:** <What this system refuses to do / out-of-scope abstractions.>

### Commands & Operational Boundaries

```bash
<install>            # e.g. uv sync / pnpm install (note required wrapper)
<fast-targeted-test> # single-file or smoke check
<full-test>          # full offline suite + concurrency/temp-dir notes
<lint-and-typecheck> # exact CI gate commands
```

- **Always:** <Safe default verification commands or workspace conventions.>
- **Ask first:** <Billed APIs/tests, schema migrations, deploys, new dependencies.>
- **Never:** <Secrets in repo, editing generated/vendored trees, unapproved prod/live flags.>

### Architecture & Named Scope Boundaries

- **Layer DAG:** `<core> <- <adapters> <- <cli/ui>` (enforced by `<architecture-test-path>`).
- **Distinct scopes (do not merge):** `<concept A>` vs. `<concept B>` (*why they stay separate*).
- **Local invariants:** <3–6 non-discoverable constraints or opt-in seam rules, each with a brief *why*.>

### Pointers

- [`DESIGN.md`](DESIGN.md) — current architecture and schemas (open before cross-module edits).
- [`<skill-or-doc-path>`](<skill-or-doc-path>) — <exact trigger condition for opening>.
````

For Claude Code, keep `CLAUDE.md` as a thin pointer instead of copying rules:

```markdown
@AGENTS.md

<!-- Tool-specific hooks or overrides only -->
```
