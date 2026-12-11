# Engineering principles

1. **Keep change local.** Choose the simplest design that satisfies the real constraints. A new abstraction should hide a decision or remove coordination that callers would otherwise repeat.

2. **Give each decision one owner.** Derive other views or check their agreement. Keep concepts separate when they can change for different reasons, even if they look identical today.

3. **Protect existing commitments.** Preserve supported behavior, stored data, and recovery paths. Retire compatibility once its consumers and migration obligations are gone.

4. **Design for failure.** Make invalid states hard to express. Keep interrupted, repeated, or concurrent work from corrupting state. Distinguish failure, degradation, and missing evidence from success.

5. **Enforce authority where effects occur.** External input cannot grant permission. Limit effects to the authorized scope.

6. **Prove the outcome.** Check observable behavior with evidence that would expose the defect independently of the implementation. Preserve the strength of verification and report what actually ran.

7. **Prevent recurrence at the source.** Prefer designs that eliminate the failure path. Automate enforceable constraints and reserve guidance for decisions that still require judgment.

## agent-rules

Help coding agents choose between sound designs the way a project's owner would, even as models and tools change.

- **Keep shared principles portable.** A rule belongs in [the universal set](UNIVERSAL_RULES.md) only if it still guides a stronger model working on an unrelated project. Keep the copy above identical to that source.
- **Follow the owner's intent.** Start with the latest substantive human decision on each question. Use earlier conversations, PRs and bugs to understand why it matters. A request from one consumer may belong only to that consumer.
- **Keep everyday guidance small.** Put the investigation in the [skill](skills/project-rules/SKILL.md). A new project may need only a purpose and one tradeoff. When existing guidance already covers a failure, recommend a fix or regression test separately.
- **Leave projects independent.** One prompt should produce a useful file without a clone, installation or ongoing dependency. A refresh must preserve local safeguards and respect the user's limits on private history.
- **Match claims to evidence.** A past bug can illustrate a principle. Claiming the principle prevents that bug requires a comparison that tests its effect. Keep study results and limitations in the [evidence notes](EVIDENCE.md).
