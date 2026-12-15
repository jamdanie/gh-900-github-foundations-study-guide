# Explain what moved and what stayed put

[Lab menu and setup](README.md)

## Try it

Compare these checkpoints with your own results:

| Checkpoint | Writer file | Shared main | Reader file |
| --- | --- | --- | --- |
| After first clone | Connected | Initial commit | Connected |
| After writer's second push | Disconnected | New commit | Connected |
| After reader fetch | Disconnected | New commit | Connected |
| After reader fast-forward | Disconnected | New commit | Disconnected |

Explain which action changed each copy. Then describe how a game observation could replace the fictional state text without changing this Git workflow.

## Check the result

Commit records selected work locally. Push transfers it to the configured destination. Fetch updates knowledge of that destination. Integration updates the current branch. This local exercise has no GitHub issues, PRs, permissions, or contribution-calendar activity.

Before moving on, explain the result in your own words. If it differs, check the current directory, saved file, and Git status.

References: [fetch](https://git-scm.com/docs/git-fetch), [push](https://git-scm.com/docs/git-push), [merge](https://git-scm.com/docs/git-merge). Reviewed November 29, 2026.

## Bonus round when both copies have new work

Start after manual step five in the disposable `reader` folder. The game cleans up its copies, so it cannot supply these folders. Check that both copies are on `main` with clean working trees and the same latest commit. Use Git Bash or a similar shell and a Git identity in both clones.

Can Git fast-forward if two people add **different files**? Save your prediction.

```sh
echo "Check the caption" > caption.txt
git add caption.txt
git commit -m "Flag caption for review"
cd ../writer
echo "Compare the diagram" > diagram.txt
git add diagram.txt
git commit -m "Add diagram check"
git push origin main
cd ../reader
git fetch origin
git rev-list --left-right --count HEAD...origin/main
git merge --ff-only origin/main
```

Expect two counts, **1 and 1**, then a refusal. The left count is work only on the current branch. The right count is work only on the fetched branch. A fast-forward can only move forward along one history. Neither tip includes the other, even though the files have different names.

If the counts differ, check `git log --oneline --graph --all` and the folder you used for each commit. Stop if the history differs from the exercise.

With one unique commit on each side and a clean reader, combine the histories locally.

```sh
git merge --no-edit origin/main
git show HEAD:caption.txt
git show HEAD:diagram.txt
git log --oneline --graph -3
git status --short
```

Both notes should print. Look for a merge commit with two parents and an empty status. If a conflict appears, use `git merge --abort` while that merge is in progress and check which files you edited. No force push is needed.

**Finish** by explaining why the first command refused to merge but the second could combine the files. Which copy has the merge commit? Only the reader, until you share it.

When finished, leave the practice folder and remove only the disposable lab folder you created in step one. Save any notes you want to keep elsewhere first.
