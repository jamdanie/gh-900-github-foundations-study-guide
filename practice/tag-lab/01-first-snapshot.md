# 1. Create the first snapshot

[Lab directory](README.md) · [Main contents](../../CONTENTS.md)

Keywords: repository, commit, observation.

Use Git Bash on Windows or a Bash terminal on macOS/Linux with Git installed and your Git author name and email already configured. Open a parent folder outside any existing repository. Use a new directory name if this one already exists.

```bash
mkdir gh900-tag-practice
cd gh900-tag-practice
git init -b main
printf '%s\n' 'Fictional exercise: the connection indicator is green.' > report.txt
git add report.txt
git commit -m "Record the first observation"
git status --short
```

The final command should print nothing: the working tree is clean. The report is invented practice data, not an observation from a particular Steam game.

**Why this step matters:** a tag will identify a committed version. Saving a file in an editor and committing it are separate actions.

If Git asks who you are, finish the identity setup in the [Git guide](../../docs/git-step-by-step.md), then retry the commit. Do not copy another person's identity.

Before continuing, run `git log --oneline`. You should see one commit. Its short hash will differ from anyone else's.

[Next step](02-name-the-version.md)
