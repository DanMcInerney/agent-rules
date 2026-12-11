---
name: greenfield-rules
description: "Interactive grill-me style Day-0 design interview to seed minimal, unhobbled project rules for a new (greenfield) repository, paired with a first-class Goal-Pivot & Repo-Split Escape Hatch that evolves and prunes AGENTS.md cleanly whenever a project's end-goal, user story, scope, or architecture changes. Use when starting a new repo from scratch, defining initial project guardrails, or pivoting an existing project's direction without accumulating stale rule bloat."
---

# Greenfield Rules & Goal-Pivot Escape Hatch

Seed lean, high-signal project rules on Day 0 through a focused interactive interview, and evolve them cleanly without scar-tissue bloat whenever the project's purpose, user story, scope, or architecture pivots.

## Mode Selection

- **Mode A — Day-0 Greenfield Seed:** Use for a new repository or early prototype with no established `AGENTS.md`.
- **Mode B — Goal-Pivot / Repo-Split Escape Hatch:** Use whenever an existing project changes its end-goal, user story, target platform/model/audience, drops a brittle approach, or splits into sibling repositories.

---

## Mode A: Day-0 Greenfield Interview (`grill-me` Style)

Run a brisk, high-leverage design interview before writing `AGENTS.md` (or line 1 of architecture). **Scale depth to blast radius:** for small, reversible software repos, condense into 1–2 turns (or one proposed draft for confirmation); for high-blast-radius, multi-repo, live-ops, or hardware systems, step through one cluster at a time (2–4 sharp questions per turn, each with a concise recommended default the user can accept or override; skip already-answered clusters):

1. **Thesis, Irreducible Waist & Anti-Goals:**
   - What is the 1-sentence goal, and what is the **irreducible core contract** vs. disposable scaffolding behind it?
   - What do we explicitly **refuse to build** (out-of-scope abstractions, compatibility layers, premature machinery)?
   - If replacing an earlier attempt or predecessor repo, what 3–5 failure modes must never return?
2. **Visibility, Ownership & External Control Planes:**
   - Will this stay private, go public/open-source, or split into a public engine + private overlay? Standalone or coupled to a parent/sibling repo?
   - What critical state lives **outside git** (live hosts, SaaS consoles, physical hardware, large unversioned caches, upstream datasets)?
3. **Blast Radius, Irreversibility & Autonomy Posture:**
   - What actions cannot be `git revert`ed (real money, hardware/fabrication, live lockouts, third-party/household users, paid APIs, multi-GB downloads, data loss)?
   - What should agents execute **autonomously by default**, what requires **quantified Ask-First**, and what is a hard **Never**?
4. **Ground-Truth Verification & Speed/Cost Bar:**
   - What can fast deterministic `exit 0` checks prove vs. what requires **non-scalar ground-truth verification** (visual frames/video, live read-only convergence probes, persisted line-by-line log autopsies, physical bench checks, or beating a simple baseline)?
   - What is the acceptable test-suite runtime ceiling and paid-eval cost cap?
5. **Single-Owner Fact Spine, Audience Split & Early Bets:**
   - Which single machine-readable source owns critical schemas/configs/parts (preventing mirrored docs)? Are there distinct doc audiences (human `README.md` vs. terse agent docs vs. shipped prompts/skills)?
   - Which early stack, model, scope, or workflow choices are explicitly **Reversible Bets**?

### Day-0 Seed Output (35–70 Lines Project Seed; `<100` Combined if Inlining Universal Rules)

Write a minimal, vendor-neutral root `AGENTS.md` using calm, direct imperatives (no ALL-CAPS emphasis like `MUST`/`NEVER`; keep `CLAUDE.md` as `@AGENTS.md` plus tool-only overrides if used; place universal laws passively in global config, code-scoped rules, or top of root without duplicating them). Include **only**:

1. **Goal & Anti-Goals** (1 sentence + 2–4 crisp refusals).
2. **Commands & Ground-Truth Verification** (exact runnable commands once initialized + any non-scalar verification requirement and runtime/cost cap).
3. **Autonomy & Blast-Radius Boundaries** (**Autonomous by Default** / **Ask First** / **Never**).
4. **Durable Invariants & Fact Owners** (only true Day-0 physics, safety, security, visibility, or narrow-waist invariants + the Day-1 mechanical sensor skeleton to wire first: e.g., import-DAG check, doc-link check, one real-seam smoke test).
5. **Reversible Bets (`Goal-Anchored`)** — a compact 3–6 row table (`Bet | Flip Trigger`) so temporary assumptions are born explicitly marked as disposable.

Never invent speculative abstractions, directory trees, file counts, or unverified commands on Day 0.

---

## Mode B: Goal-Pivot & Repo-Split Escape Hatch

When the project's purpose, user story, target domain/hardware/model, or architecture shifts, **never append new rules on top of obsolete ones**. Execute this atomic 4-step sweep in the pivot PR:

1. **Declare the Pivot Delta & Scope:** Write a crisp summary for user confirmation (if not already explicit):
   - *Superseded goal/bet* → *New goal/bet* → *Invalidated assumptions, surfaces, and proposed code/artifact deletions vs. rules-only cleanup*.
2. **3-Bucket Rule Triage on `AGENTS.md` (Zero Bloat, Zero Amnesia):**
   - If no root `AGENTS.md` exists yet, first inventory fragmented `CLAUDE.md` and rule-bearing root docs (`VISION.md`, `DESIGN.md`, etc.) to consolidate into `AGENTS.md`.
   - **Invariant-Anchored** (physics, safety, security, math, OS/host contracts, CI gates) → **Carry forward untouched** (never accidentally drop CI or safety checks during a simplification reset).
   - **Goal-Anchored & Reversible Bets** invalidated by the pivot → **Rewrite or delete in place** (update `Goal`, `Anti-goals`, and `Reversible Bets`; name retired paths/paradigms as brief anti-goals *only* if agents are likely to resurrect them).
   - **Legacy Coexistence** (if old subsystems cannot be deleted in the same PR) → Add one explicit **Canonical vs. Legacy** line (`extend X; treat Y as legacy maintenance-only`) so superseded patterns never co-equalize with the new core.
3. **Cross-Surface, Nested-Rules & Sensor Re-Sync:**
   - Sweep **nested `AGENTS.md` files, repo-local `.agents/skills/`**, competing root docs (`README.md`, `DESIGN.md`), build/deploy scripts, and existing sensors for contradicted defaults.
   - Delete scrapped code/generators in the same diff **when confirmed in Step 1** (otherwise list them cleanly as follow-up deletions), **repair or delete** any sensor whose schema changed, and bind sensors **dynamically** to active defaults/globs (never version-pinned snapshots).
   - Flag any stale local agent memories (`memory/*.md`) referencing retired paths so they do not poison future sessions.
4. **Repo-Split / Spinoff Exit Hatch (When Decomposing a Monolith):**
   - If core layers spin out into sibling repos (e.g., public engine vs. private overlay, or shared library extraction), stamp a 2-line **Ecosystem Ownership Boundary** at the top of `AGENTS.md` and `README.md` naming what stays here vs. what moved upstream (plus any leak boundary) so agents never re-implement extracted features in the wrong repo.

## Verification Gate

Before finishing either mode:

1. Run the **line-by-line deletion test** (*"Would removing this cause a frontier agent to make a real mistake?"*) and confirm root `AGENTS.md` stays well under **150 lines** combined (strictly `<200`; Day-0 project seed **35–70 lines**, `<100` combined if inlining universal rules).
2. Verify every command, relative link, and sensor claim matches live files — zero universal-law duplication, zero volatile feature counts, and zero secrets, PII, or local user paths.
3. Run the repo's relevant doc/lint/boundary checks post-edit and report the Pivot Delta (if Mode B), updated line/word count, pruned rules, and any new mechanical sensors recommended.
