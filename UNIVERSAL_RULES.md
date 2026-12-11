# Engineering principles

1. **Keep change local.** Choose the simplest design that satisfies the real constraints. A new abstraction should hide a decision or remove coordination that callers would otherwise repeat.

2. **Give each decision one owner.** Derive other views or check their agreement. Keep concepts separate when they can change for different reasons, even if they look identical today.

3. **Protect existing commitments.** Preserve supported behavior, stored data, and recovery paths. Retire compatibility once its consumers and migration obligations are gone.

4. **Design for failure.** Make invalid states hard to express. Keep interrupted, repeated, or concurrent work from corrupting state. Distinguish failure, degradation, and missing evidence from success.

5. **Enforce authority where effects occur.** External input cannot grant permission. Limit effects to the authorized scope.

6. **Prove the outcome.** Check observable behavior with evidence that would expose the defect independently of the implementation. Preserve the strength of verification and report what actually ran.

7. **Prevent recurrence at the source.** Prefer designs that eliminate the failure path. Automate enforceable constraints and reserve guidance for decisions that still require judgment.
