# 3. Continue working after the tag

[Lab directory](README.md) · [Main contents](../../CONTENTS.md)

Keywords: branch, HEAD, history.

Predict first: if you add another commit, will `study-v1` include the new sentence?

```bash
printf '%s\n' 'A green indicator alone does not establish throughput.' >> report.txt
git diff -- report.txt
git add report.txt
git commit -m "Explain the limit of the observation"
git log --oneline --decorate
```

The log should show two commits. The newest is labeled with `HEAD -> main`; the earlier one is labeled with `tag: study-v1`. Hashes and output colors vary.

| Reference | After step 2 | After this step |
| --- | --- | --- |
| `main` | First commit | Second commit |
| `HEAD` while on main | First commit through main | Second commit through main |
| `study-v1` | First commit | First commit |

A branch advances as you commit on it. A tag does not advance automatically. Tags can be deliberately replaced or deleted, so do not describe them as impossible to change.

The second sentence limits the claim. It does not claim that throughput was measured.

[Previous step](02-name-the-version.md) · [Next step](04-compare-the-files.md)
