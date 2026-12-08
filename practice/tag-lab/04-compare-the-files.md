# 4. Compare the old and current report

[Lab directory](README.md) · [Main contents](../../CONTENTS.md)

Keywords: show, diff, committed content.

```bash
git show study-v1:report.txt
git show HEAD:report.txt
git diff study-v1 HEAD -- report.txt
git status --short
```

The first command prints one sentence. The second prints both sentences. The diff should include this added line:

```diff
+A green indicator alone does not establish throughput.
```

In `study-v1:report.txt`, the text before the colon selects a version and the text after it selects a path. Neither `show` command replaces your current file.

`git diff study-v1 HEAD` compares the tagged version with the current commit. The `--` separates version arguments from the file path. An ordinary `git diff` without these version arguments answers a different question: what tracked changes are unstaged?

The last command should still print nothing. Inspecting older content did not make the working tree dirty. If the second sentence is absent from both versions, return to step 3 and check whether its commit succeeded.

[Previous step](03-move-the-branch.md) · [Next step](05-explain-the-change.md)
