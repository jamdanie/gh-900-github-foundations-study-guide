# Did my branch delete the schedule?

[Lab directory](README.md) · [Review a pull request](10-review-a-pull-request.md)

You corrected one word in a quiz. Someone else added a study schedule on `main`. Now a comparison shows a **D** beside the schedule. Before you start trying to restore it, find out which two snapshots Git compared.

Use Git 2.28 or newer in Git Bash, macOS Terminal or a Linux shell. No account, remote or Python needed. Start outside your other repositories. Run each block separately and stop if any command fails.

## Give both branches a starting point

```sh
mkdir gh900-comparison && cd gh900-comparison && git init -b main
```

If the folder already exists, start in another location. The identity below stays in this disposable repository.

```sh
git config --local user.name "Study Lab"
git config --local user.email "study@example.invalid"
printf 'Send commits with git fetch.\n' > quiz.txt
git add quiz.txt
git commit -m "Draft a quiz question"
git switch -c fix-answer
printf 'Send commits with git push.\n' > quiz.txt
git add quiz.txt
git commit -m "Correct the command"
git switch main
printf 'Meet on Thursday.\n' > schedule.txt
git add schedule.txt
git commit -m "Add study schedule"
git log --oneline --graph --all --decorate
```

Find the draft commit. Each branch has made one change since that point. Which branch has ever seen the schedule?

## Compare the tips

```sh
git diff --name-status main..fix-answer
```

<details>
<summary>Why does the schedule show up as deleted?</summary>

You should see `M quiz.txt` and `D schedule.txt`. Imagine making the current snapshot of main look exactly like the current snapshot of fix-answer. You’d have to change the quiz and remove the schedule. Git hasn’t changed either file. The schedule only exists on main because it was added after the split.

</details>

## Compare the proposed change

```sh
git diff --name-status main...fix-answer
git diff main...fix-answer -- quiz.txt
```

<details>
<summary>Which lines would you review in a pull request targeting main?</summary>

Only `M quiz.txt` appears. The three-dot comparison starts at the shared draft and ends at fix-answer. You should see the line with `fetch` removed and the line with `push` added. GitHub uses this comparison for a pull request. The schedule was absent from both the draft and fix-answer.

Swap the names in the first command. With `fix-answer...main`, you’ll see `A schedule.txt`. The right side tells you whose changes you’re inspecting.

</details>

## Test the prediction

Will the Thursday meeting survive? Check that you’re on main with a clean working tree before merging in this practice folder.

```sh
git status -sb
git merge --no-edit fix-answer
git ls-files
cat quiz.txt schedule.txt
```

Both files should be present. The quiz says `git push` and the meeting is still on Thursday. Each branch changed a different file. If both branches had edited the same line, you might have had a conflict to resolve.

**Cleanup.** Leave the folder with `cd ..`. You can keep it to inspect the history or remove just the disposable gh900-comparison folder in your file manager.

See [GitHub’s branch comparisons](https://docs.github.com/en/pull-requests/reference/branches) and [git diff](https://git-scm.com/docs/git-diff). The dots here describe `git diff`. Don’t carry that interpretation over to commit lists in `git log`.
