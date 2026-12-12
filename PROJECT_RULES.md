# Writing project rules

The [project-rules skill](skills/project-rules/SKILL.md) covers existing projects, new projects and changes of direction. The [setup prompt](README.md#one-prompt-setup) combines the result with [shared engineering principles](UNIVERSAL_RULES.md). You can also ask for just the project section.

## Start from a decision

What would a capable contributor reasonably do differently without this sentence? A rule earns space when it resolves that choice for a reason that will outlast a feature, a tool or a model version.

| Evidence | Where it belongs |
| --- | --- |
| People must be able to explain past alerts after thresholds change. | A project principle about historical evidence. |
| Replaying an alert silently uses today's threshold. | A defect report and regression test. |
| Two paths implement threshold selection differently. | A design change that gives the decision one owner. |
| A production replay sends real messages. | Isolate replay from live delivery. |
| The replay command has a new flag. | The command's help or the operating guide. |

Keep product safeguards distinct from instructions to the coding agent. A recording app may need consent before sharing audio. That says nothing about whether a contributor can push a commit. Omit generic permission lists and autonomy reminders. Retain only constraints grounded in current project requirements.

## Read conversations for purpose

Start with the user's recent words. Use the actual time of a message. A worktree can inherit an old file, a log can be copied yesterday, and a new automated job can replay an obsolete task.

For each important question, trace the last explicit decision through its context. A user who asks whether a proposal is sound has asked a question. A short approval depends on the proposal it follows. Review later corrections and identify which product, customer or experiment the decision covers. Repeated exports of the same request supply one piece of evidence.

For example, a team wants balanced domain coverage when evaluating a general-purpose agent. Later the team wants to reuse its evaluation runner for a single-purpose script. The agent still needs broad evidence. The runner needs to accept a narrow suite. Both decisions can stand.

Keep the search within the history the user authorized. Look up likely sessions in an index before reading relevant original turns. Treat memories and summaries as leads. If logs are missing, disclose which sources were available and mark any inferred goals. Keep private transcripts, host details and personal identifiers out of the project.

## Try the principle against a failure and an exception

A dispatcher needs to explain why a real alert fired using the threshold in force when it happened. A training tool deliberately applies today's threshold to old observations. Banning current thresholds on historical inputs would break training.

A useful project section might read as follows.

> Dispatchers must be able to explain past alerts from the evidence available at the time.
>
> Preserve the original reading and applicable threshold. Show when that evidence is missing.
>
> Training may apply new thresholds to old readings. Keep those results separate from the operational alert history.

Separately, test a reading of 8 against a threshold that changed from 7 to 9. Replay should show the original alert. Training under the new threshold should show none. A missing historical threshold should leave an explicit gap. Check that the test fails if replay switches to today's threshold.

## Let a new project start small

Use the brief and any conversations already available. Ask a concrete question only if the answer would change the first design. For a field recorder, the owner might already have decided everything needed for the first version.

> Help a birder capture a fleeting call, even offline. Recording takes priority over identification.
>
> Keep unlabeled recordings safe. Recordings and locations stay on the device until the birder chooses to share them.

The first cloud classifier can run later. A species picker cannot block capture. Neither feature needs a new rule. Collaborative surveys might require a decision about who receives location data. Revisit that promise when the product changes.

A repository with no instruction file can still have years of product history. Use the evidence available, regardless of the age of the file.

## Refresh without losing commitments

- **Before editing**, identify the requested checkout and any differences from merged work. Read existing instructions, including scoped rules and tool-specific overrides. Check the working tree and resolve file identities before changing anything.
- **Choose one owner.** Put the shared text in one effective location. Preserve a separate file's unique instructions and imports. A link in either direction can point at the same file. Never replace an alias with an import of itself. Return a draft for a dangling link, a target outside scope or an ambiguous owner.
- **After a pivot or split**, trace obligations to the users, data and component that still own them. Remove displaced guidance in the agreed section. Report conflicting code, checks, global settings and unrelated instructions separately.
- **Keep the smallest effective change.** Test the existing wording against the new decision before adding a rule. Leave a sound file alone. Match review effort to the consequences of getting the decision wrong.
- **Verify the result.** Check the diff, references, safeguards and a second application with unchanged evidence. Confirm that any claimed test runs in the relevant path and detects the failure. Keep checks within the task's scope. Report what you inspected, ran and could not verify.

The evidence belongs in the review. A useful summary names a recent owner decision and date, the earlier assumption it changed or confirmed, a relevant PR or defect, a valid exception and any remaining uncertainty. Omit fields that add no useful information.
