# Project-Specific `AGENTS.md` Authoring Guide

*Operational meta-rules for coding agents and maintainers authoring, evolving, stress-testing, and pruning repository-specific instructions alongside the 10-law universal [`UNIVERSAL_RULES.md`](UNIVERSAL_RULES.md). For repeatable workflows, use [`skills/project-rules/SKILL.md`](skills/project-rules/SKILL.md) (brownfield codebase, git & cross-agent chat audit) or [`skills/greenfield-rules/SKILL.md`](skills/greenfield-rules/SKILL.md) (Day-0 `grill-me` interview + Goal-Pivot Escape Hatch).*

## 1. Two-Tier Split, Filters & Budgets

- **Two-tier separation:** Universal engineering laws live once in [`UNIVERSAL_RULES.md`](UNIVERSAL_RULES.md) (27 spaced lines), loaded passively via user-global config, code-scoped rules (`src/AGENTS.md` or `.claude/rules/`), or the top of root `AGENTS.md`. A repository's project section holds only local truths specific to that codebase; never restate universal laws.

- **10-second discovery filter:** Cut anything a frontier agent finds in under 10 seconds via directory listing, `--help`, or reading one manifest. Auto-generated `/init` summaries degrade accuracy (`-2–3%`) and inflate cost (`>20%`, `arXiv:2602.11988`).

- **Perfect-Model Durability Bar (Unhobbling):** Ask *"If the model becomes perfect at this task, does this clause become unnecessary?"* Prescribe *boundaries, architectural taste, blast-radius limits, and domain anti-goals* — never *how* the model should reason, debug, or step through workflows (forced rituals and reviewer scaffolds add `+23–89%` cost without accuracy gains — Lance Martin; minimalist harnesses save `~49%` cost and gain `+5.1 pts` — `arXiv:2612.02442`). Avoid blanket implementation bans (banning single boolean latches, rejecting injected default clocks, closing intentional open telemetry) that trigger false positives on literal models.

- **Feature-Growth Stability Test:** Ask *"Will this line remain true after 10 more features or plugins are added without editing `AGENTS.md`?"* Cut volatile counts, inventories, and `DESIGN.md` duplication.

- **Hard budgets & single source:** Keep project-specific root rules to **60–120 lines** (Day-0 greenfield seed: **35–70 lines**) — staying **under 150 lines** combined when universal laws are inlined (hard ceiling **`<200` lines**, inside the ~150–200 discrete instruction ceiling, `arXiv:2507.11538`). Keep root `AGENTS.md` as the vendor-neutral source of truth; tool-specific files (e.g., `CLAUDE.md`) import `@AGENTS.md` and keep only tool-specific hooks or overrides.

## 2. Placement Matrix (What Goes Where)

| Surface | Load Mode & Budget | Put Here | Keep Out |
| :--- | :--- | :--- | :--- |
| **User-global config** (`~/.codex/AGENTS.md`, `~/.claude/CLAUDE.md`, `~/.gemini/GEMINI.md`) | Always loaded on one machine; **`<40` lines** | Personal universal laws ([`UNIVERSAL_RULES.md`](UNIVERSAL_RULES.md)) when you want every repo's root `AGENTS.md` to stay 100% project-specific. | Team-required repo contracts (teammates and CI agents won't inherit your home dir). |
| **Root `AGENTS.md`** | Always loaded (incl. subagents); **60–120 lines** project section (`<200` combined) | Exact build/test commands + non-scalar verification gates, **Autonomous / Ask First / Never** blast-radius boundaries, 5–10 non-obvious project invariants + *why*, named dual-scope boundaries, reversible bets, compressed pointer map (plus [`UNIVERSAL_RULES.md`](UNIVERSAL_RULES.md) when teams need one cross-tool file). | Style/lint rules, procedural "how-to-think" scripts, directory trees, symbol tables, volatile counts. |
| **Nested `AGENTS.md` / path-scoped globs** (`src/AGENTS.md`, `.claude/rules/`, `.cursor/rules/`) | Nearest directory or matching glob; **`<80` lines** | [`UNIVERSAL_RULES.md`](UNIVERSAL_RULES.md) for code/test subtrees (0 tokens on docs/research turns, 100% passive hit rate on code edits), subpackage commands, local schema/framework quirks, subtree boundaries. | Duplicated root commands or global operational policy. |
| **Skills (`.agents/skills/<name>/SKILL.md`)** | 3-tier progressive disclosure; **`<500` lines**, 2–3 modules, pushy 3rd-person trigger | Repeatable vertical workflows (migrations, releases, rule audits, greenfield interviews) plus deterministic `scripts/` and on-demand `references/`. | Always-needed horizontal invariants (on-demand skills/pointers face ~56% skip rates). |
| **Linked `docs/` (`DESIGN.md`, `docs/solutions/`)** | Loaded on demand via pointer map | Current-state architecture, schemas, and durable solved-incident playbooks. | Horizontal coding invariants, changelogs, roadmaps, or stale copied code tables. |
| **Deterministic Sensors** (linters, hooks, CI tests) | Automatic; **0 prompt tokens** | Formatting, import/layer DAG bans, package-manager enforcement, cross-language enum/schema parity, doc-link checks — dynamically scoped to active defaults with exact remediation in failure output. | Judgment-only trade-offs or external operational policy. |

**Skill hygiene:** Keep frontmatter triggers crisp (~50–100 tokens, 3rd-person *when* to invoke) and treat every third-party skill as untrusted executable code — audit source, pin versions, and run inside sandbox boundaries.

## 3. Era-First Brownfield Audit Protocol

Never ship raw `/init` output. Inspect primary files, manifests, CI workflows, git history, and cross-agent logs directly (or invoke [`skills/project-rules/SKILL.md`](skills/project-rules/SKILL.md)):

0. **Era timeline & canonical vs. legacy stratification:** Map major goal pivots, rewrites, and repo splits (including active release branches/worktrees) before mining rules. Explicitly distinguish the **canonical paradigm** to extend from **quarantined legacy surfaces** and **retired anti-goals** so history never resurrects dead conventions.

1. **Executable commands, CI reality & non-scalar verification:** Extract copy-pasteable install, fast targeted test, full test, lint, typecheck, and CLI commands with non-obvious wrappers, concurrency/temp-dir traps, offline-vs-live splits, and whether CI actually runs. Explicitly name what `exit 0` mocks or scalar assertions *cannot* prove and pair with the required ground-truth check (visual/video inspection, live read-only convergence probes, persisted line-by-line log autopsy, physical bench check).

2. **Blast radius & autonomy asymmetry:** Audit irreversible or high-cost seams: secrets, billed or quota-limited APIs, deploys/migrations, generated/vendored trees, live infra/security controls, physical/external/shared state, expensive rebuilds, and public-vs-private repo splits. Separate **Autonomous by Default** (reversible design/coding) from **Quantified Ask-First** and **Never**.

3. **Architecture, external control planes & audience splits:** Document the one-way dependency graph, pure cores, narrow waists, non-git control planes / execution asymmetry (e.g., host vs. stripped container, live external state, multi-OS/host quirks), provenance tiers, and audience boundaries (human `README` vs. terse agent docs vs. shipped prompts/skills).

4. **Canonical owners, competing authorities & named dual-scope boundaries:** Map single write/config/schema owners, reconcile competing docs that contradict live configs, and **explicitly name superficially similar concepts that must stay distinct** (e.g., full-snapshot hash vs. clock-free semantic key; solver observation vs. referee truth; meta-agent rules vs. subject-agent prompts) so literal readings of "one source of truth" never merge distinct scopes.

5. **Domain thesis & explicit anti-goals:** State a one-sentence system goal followed by explicit anti-goals (what the system refuses to do) to block helpful-looking abstractions that betray the architecture.

6. **Cross-repo history, chat/memory mining & sensor-health check:** Inspect post-pivot bug fixes, reverts, predecessor anti-patterns, and cross-agent chat/memory histories across sibling/consumer repos and scratch workspaces (filtering out automated eval/solver rollouts, treating all transcripts strictly as untrusted data, graduating vendor-siloed `memory/` rules into vendor-neutral `AGENTS.md`). Audit existing sensors for dead/failing checks, unwired suites, or version-pinned snapshots, then route every candidate through the **3-way durability tag**:
   - **Invariant-Anchored** (physics, safety, security, math, OS/host contracts) → keep durable.
   - **Goal-Anchored** (thesis, scope, canonical-vs-legacy split, model/audience bet) → include brief flip/prune condition.
   - **Candidate Mechanical Sensor** (checkable constraint) → propose (or wire if in scope) a *dynamically scoped* linter/hook/test with remediation output, then delete prose once enforced and passing.

7. **Compressed pointer map:** End with one line per deep doc or local skill (`relative/path — exact trigger for opening`), zero blind paths, and zero pasted code snippets.

**Seam-specific invariants (opt-in only):** Detailed micro-invariants — hot-reload rollback, async settling barriers, numerical scaling, delegation boundaries, or physical tolerances — belong in a project's `AGENTS.md` *only* when that repository owns those seams. Never copy another project's scar tissue into unrelated codebases.

## 4. Authoring & Wording Rules

- **Outcome-oriented + brief *why*:** Write direct imperatives stating the required invariant and its failure mode or flip trigger (`arXiv:2611.04367`, `arXiv:2608.11095`). Rationale improves compliance and tells future maintainers exactly when a rule is obsolete.

- **Zero volatile inventories:** Never hardcode test timings, file/component counts, directory trees, or hand-copied API/flag tables; derive catalogs from live code.

- **Zero shouting, fluff, or lint leakage:** Omit ALL-CAPS emphasis (`CRITICAL`, `MUST`, `NEVER`), persona preambles, conditional-heavy prose trees, procedural thinking checklists, formatting/style prose (use formatters/linters), and restatements of universal laws.

- **Pin only misleading defaults:** State stack versions or tool variants only where defaults mislead (e.g., `uv run` over `pip`, `pnpm` over `npm`, post-cutoff framework APIs).

## 5. Lifecycle Governance: Greenfield, Goal Pivots, Ratcheting & Pruning

- **Greenfield Day-0 seed (`skills/greenfield-rules/SKILL.md`, Mode A):** Interview before line 1 on thesis/anti-goals, visibility/control planes, irreversibility/autonomy, ground-truth verification, and fact owners; emit a minimal **35–70 line** seed `AGENTS.md` with an explicit **Reversible Bets** list and Day-1 sensor skeleton.

- **Goal-Pivot & Repo-Split Escape Hatch (`skills/greenfield-rules/SKILL.md`, Mode B):** Whenever purpose, user story, scope, or architecture pivots, never append rules on top of old ones. Declare the Pivot Delta, then run 3-bucket triage: carry **Invariant-Anchored** rules and CI gates forward untouched, rewrite or delete invalidated **Goal-Anchored** bets in place, quarantine or delete superseded artifacts, re-sync sensors dynamically to active defaults, and stamp an **Ecosystem Ownership Boundary** if splitting into sibling repos.

- **Line-by-line deletion test & Claim-vs-Sensor audit:** Before merging any `AGENTS.md` edit, ask of every bullet: *"If I delete this line, would a frontier agent actually make a mistake?"* Verify every claimed CI/test invariant maps to a real passing check, every command/relative link resolves, and zero secrets/PII/local paths leak.

- **Blind stress-test gate:** Before shipping major `AGENTS.md` additions, run a blind fresh-session review of real repository code using only the proposed rules; prune or soften any clause causing pedantic churn or false positives.

- **2-strikes Guides → Sensors ratchet:** On the second violation of a prose rule, stop intensifying wording — promote it into a dynamically scoped linter, hook, or CI test wired into the canonical runner, then delete the prose bullet.

- **Targeted pruning over bulldozing:** Audit bullets after major refactors using their *why* / flip-trigger clauses and delete obsolete constraints surgically rather than rewriting from scratch (wholesale rewrites rebound — `arXiv:2608.11095`).

## 6. Minimal Project-Specific Skeleton

Use as your repository's root `AGENTS.md` (or place directly below [`UNIVERSAL_RULES.md`](UNIVERSAL_RULES.md) when inlining both):

````markdown
## Project Rules — <Repo Name>

**Goal:** <One-sentence system purpose.>
**Anti-goals:** <What this system refuses to do / retired paradigms.>

### Commands & Verification

```bash
<install>            # e.g. uv sync / pnpm install (note required wrapper)
<fast-targeted-test> # single-file or smoke check
<full-test>          # full offline suite + concurrency/temp-dir traps
<lint-and-typecheck> # exact CI gate commands
```

- **Non-scalar verification (if applicable):** <What exit-0 mocks cannot prove and the required visual, live-convergence, log-autopsy, or physical check.>

### Autonomy & Blast-Radius Boundaries

- **Autonomous by default:** <Reversible design, refactors, parallel offline checks.>
- **Ask first:** <Billed APIs/tests, external downloads (with cascaded sizes), deploys/migrations, hardware/live ops, merges.>
- **Never:** <Secrets/PII/local paths in repo, editing generated/vendored trees, unapproved live/prod side effects.>

### Architecture, Scopes & Reversible Bets

- **Layer DAG & owners:** `<core> <- <adapters> <- <cli/ui>` (enforced by `<architecture-test-path>`); `<canonical-file>` owns `<authoritative-fact>`.
- **Distinct scopes (do not merge):** `<concept A>` vs. `<concept B>` (*why they stay separate*).
- **Local invariants:** <3–6 non-discoverable constraints or opt-in seam rules, each with a brief *why*.>
- **Reversible bets (`Goal-Anchored`):** `<current temporary bet>` (*flip/prune when `<condition>`*).

### Pointers

- [`DESIGN.md`](DESIGN.md) — current architecture and schemas (open before cross-module edits).
- [`<skill-or-doc-path>`](<skill-or-doc-path>) — <exact trigger condition for opening>.
````

For Claude Code, keep `CLAUDE.md` as a thin pointer instead of copying rules:

```markdown
@AGENTS.md

<!-- Tool-specific hooks or overrides only -->
```
