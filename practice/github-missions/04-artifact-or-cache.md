# 4. Keep a report or reuse dependencies

[Mission directory](README.md) · [Main contents](../../CONTENTS.md)

Keywords: Actions, artifact, cache, evidence.

A fictional workflow checks the links in the study group's guide. It downloads dependencies, runs the check, and produces a report.

| File group | Purpose |
| --- | --- |
| Downloaded dependencies | Avoid downloading the same reusable files every run |
| Link-check report | Let a reviewer inspect the output from this particular run |
| Credential file | Contains an access token |

## Choose where each belongs

**Worked answer:** Dependencies may suit a cache. The run's report suits an artifact. The credential file belongs in neither.

Caching helps reuse files between runs. Artifacts preserve job output for later inspection or use in another job. A workflow should still be able to obtain or recreate dependencies if its cache is unavailable.

## Inspect a run

Open an Actions run in a repository you can read. Identify its commit, status, jobs, and any artifacts. If no artifact exists, record that fact; do not assume a report was uploaded because the job ran. You can also complete this exercise from the fictional table without running Actions.

For this exercise, a useful report would identify the checked commit, the links checked, and any failures. Those are proposed report requirements, not a claim that GitHub automatically inserts them into every artifact.

## Change the evidence

You find a report from yesterday's successful run, but today's change edits navigation. Is yesterday's artifact enough to show the new links work?

**Answer:** No. Match the evidence to the changed commit and the checks performed. A report from another version may help investigate, but it does not establish the new version's result.

Finish when you can explain the purpose of each stored file and which run produced the evidence. This exercise does not require enabling a workflow or using paid compute.

Source: [Dependency caching and artifacts](https://docs.github.com/en/actions/concepts/workflows-and-actions/dependency-caching).

[Previous mission](03-read-a-filtered-board.md) · [Return to mission directory](README.md)
