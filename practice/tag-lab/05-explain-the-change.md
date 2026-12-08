# 5. Write an accurate version summary

[Lab directory](README.md) · [Main contents](../../CONTENTS.md)

Keywords: release notes, evidence, scope.

Read the commits since the checkpoint:

```bash
git log --oneline study-v1..HEAD
```

In this exercise, exactly one commit should appear. The range asks for commits reachable from `HEAD` that are not reachable from `study-v1`.

A supported summary is:

> Added a sentence explaining that the fictional green connection indicator does not establish throughput.

An unsupported summary is:

> Tested the network and improved throughput.

No network test or throughput change happened in this lab.

A GitHub release is based on a tag and can carry release notes and files. This exercise has created only a local tag. More importantly, the new explanatory sentence is **after** `study-v1`; notes for a release at that tag should not claim to include it. If you later choose to publish the newer content, first select the commit that actually contains it and use an appropriate new version tag.

Read [tags and release notes](../../docs/tags-and-release-notes.md) before publishing. For a game session, separate what you observed, what you changed, and what remains untested.

[Previous step](04-compare-the-files.md) · [Next step](06-check-your-understanding.md)
