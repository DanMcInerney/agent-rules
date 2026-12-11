# Evidence and limitations

Updated December 11, 2026

[The principles](UNIVERSAL_RULES.md) are design judgments. The number seven reflects how we grouped them. We have no controlled estimate of their effect on bug rates, task success or cost. The [project skill](skills/project-rules/SKILL.md) is a way to maintain local guidance as intent changes.

## What informed the design

### Put only useful decisions in everyday context

[Gloaguen et al., v3, §4.2](https://arxiv.org/pdf/2602.11988v3#page=6) measured 20% and 23% higher inference cost with generated context files on two benchmarks. The small decreases in resolution rate were statistically inconclusive. [Lulla et al., v2](https://arxiv.org/pdf/2601.20404v2#page=3) observed 28.64% lower median runtime and 16.58% fewer median output tokens with existing files in their sample. Their output check left functional correctness open. These studies used different files, agents and tasks.

[Khatri](https://arxiv.org/abs/2607.27250) compared context strategies across 288 runs of two agents on 17 tasks and found no measurable correctness gain. A useful question for a particular file is which choice a contributor would make differently after reading it. [IFScale](https://arxiv.org/abs/2507.11538) measured keyword inclusion in reports. It provides little basis for a particular Markdown line count.

### Make the important decisions accessible

In [Vercel's Next.js evaluation](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals), the agent skipped the optional skill in 56% of cases in one condition. The successful passive approach included a compressed index pointing into available documentation. That result concerns one framework and retrieval setup. Here, everyday choices live in the project file and the investigation runs on demand.

[SkillsBench v4, finding 6](https://arxiv.org/pdf/2602.12670v4#page=8) reported an average gain of 16.6 percentage points with curated skills overall. Comprehensive documentation showed a 0.7 point gain in its small subgroup, with larger gains in more focused groups. The earlier [v1](https://arxiv.org/pdf/2602.12670v1#page=7) reported a decrease in that subgroup. These comparisons inform an editing preference for focused guidance. They leave the best length for any given task open.

### Preserve authority and make obsolete workarounds removable

[Shanto et al.](https://arxiv.org/abs/2611.02383) found divergent guidance in 16.1% of 386 paired sections. That supports checking independent instruction files for decisions that could disappear during consolidation. [Skill-Inject](https://arxiv.org/abs/2602.20156v3) examined attacks delivered through skill files. The setup prompt limits writes and pins the retrieved content. Its hashes rely on a trusted copy of the prompt. They cannot make the model respect permissions. Enforce consequential limits where actions occur.

[Chakrabarti v2](https://arxiv.org/abs/2608.11095v2) studied instruction growth and tested ways to remove stale guidance. [Freehand v2](https://arxiv.org/abs/2612.02442v2) found that the effect of simplifying the surrounding tools varied by model. Reconsider a workaround after an upgrade and preserve the underlying user commitment. A stronger model still needs to know which audience, tradeoff or access boundary the owner chose.

## What our trials showed

### Earlier review and setup trials

An initial reviewer used a 1,143-word draft of 26 rules. Its findings included real defects and unnecessary objections. One objection targeted an injected clock just because it had a default. The reviewer could already supply a deterministic clock. That distinction explains why the current wording leaves implementation choices open.

A hardening change touched 83 files before another review. The second reviewer used a 508-word intermediate version of ten rules and more explicit instructions to exclude stylistic objections. It raised one of four previously identified false-positive patterns and found additional issues. The published ten-rule draft later reached 535 words. Changing the repository, instructions and rule text together prevents attributing the difference to a single cause. Matching a known defect to a principle after the fact also gives no estimate of detection.

Six project histories informed the design. Reviewers had been given common categories, so their use of those categories was expected. Five earlier setup trials used one model on existing repositories, all without a root `CLAUDE.md`. These runs did not cover aliases, fresh projects or the current wording. The [earlier report and bibliography](https://github.com/DanMcInerney/agent-rules/blob/8a666c9ee7d3333fe5ce7d14ee926d4215c86831/README.md#verified-references) remain available for historical context. Use the qualified findings above when discussing results.

### Four subsequent project reviews

We compared proposals against actual user messages, PRs, selected bugs and existing safeguards. The request to prioritize recent human decisions came during the trials. A fresh reviewer then repeated the intent analysis on one project with the revised instructions. It recovered the broader goal, counted a repeated message once and correctly separated a merge approval from a design decision.

- A decision about when to review combined work appeared in a consumer's conversation. The requested checkout still used the older policy.
- A general evaluation tool and one of its consumers had different reasons for choosing representative tasks. Applying the consumer's domain mix everywhere would have excluded legitimate focused suites.
- A release request changed how a project ran checks. It gave no reason to permanently rule out a future verification method.
- A requirement to demonstrate a model's contribution was stronger than the check enabled by default. Keep the requirement and report the gap separately.

These examples show why we distinguish stated intent, shipped behavior and verified enforcement. No private transcripts are needed to use the resulting rules.

## How to test the next revision

First exercise the [setup cases](tests/README.md). For an effectiveness comparison, freeze a pre-fix revision, confirmed defects and acceptable counterexamples. Compare project instructions alone with the original, ten-rule and current variants. Use identical tasks, tools, model settings and budgets across conditions, repeat with fresh sessions and conceal the condition from reviewers. Record accepted changes, missed bugs, false positives, unrelated edits and cost separately. Reserve an unseen project to test transfer.
