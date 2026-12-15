# Two working copies and one shared repository

[Table of contents](../../CONTENTS.md) · [Command dictionary](../../docs/command-dictionary.md)

Practice push, fetch, and integration without internet access or a GitHub account. Choose the game below for a guided run or follow the six steps by hand.

## Manual lab

Use Git 2.28 or newer and an editor. Start in a new empty folder outside an existing repository. Run the steps in order and track the directory named in each step.

1. [Create a remote on your own computer](01-create-local-remote.md)
2. [Create a second working copy](02-create-reader.md)
3. [Push a new observation](03-push-observation.md)
4. [Fetch without changing the working file](04-fetch-and-inspect.md)
5. [Apply the inspected change](05-fast-forward.md)
6. [Explain what moved and what stayed put](06-explain-the-boundaries.md)

## Play the remote game

From the downloaded guide’s top folder, use Python 3.11+ and Git 2.28+. Try the walkthrough first, then predict each change with the answer letters shuffled.

```sh
python scripts/remote_game.py --demo
python scripts/remote_game.py --shuffle
```

If your computer uses `python3` or `py`, substitute that launcher. Check `git --version` if setup fails. The game creates its own temporary copies, runs Git locally and removes those copies when you finish or enter **Q**. It leaves the manual lab alone.

Each round asks which of four displayed places gets the new report. The letters stay fixed during a session. Watch the location names when you replay.

<details>
<summary>Check your predictions without installing anything</summary>

| After this action | What now says Disconnected? | What can you still observe? |
| --- | --- | --- |
| Writer saves, stages and commits | Writer’s main branch | The shared copy still says Connected. |
| Writer pushes | Shared main also has it | The reader’s last known copy of shared main is stale. |
| Reader fetches | Reader’s `origin/main` catches up | Opening the reader’s file still shows Connected. |
| Reader fast-forwards | Reader’s working file catches up | All four reports agree. |

The game tracks only these four places. For example, the final merge also moves the reader’s local branch.

</details>

**Finish** when you can explain how the reader can inspect the new report with `git show origin/main:report.txt` while the file in the editor still shows the old report. Try it yourself in [step four](04-fetch-and-inspect.md).

## What the folders mean

| Folder | Role |
| --- | --- |
| shared.git | Bare repository receiving pushes |
| writer | Working copy where the observation changes |
| reader | Working copy that fetches and integrates it |

The two copies simulate collaboration; they are not two people. The states are fictional. You can later record an actual [game or visual-lab observation](../../docs/visual-learning-resources.md), but no purchase is needed.

If staging is unfamiliar, complete the [staging lab](../staging-lab/README.md) first. The finish condition here is explaining why fetch did not change reader's file but integration did. This lab does not create GitHub contributions; publishing to GitHub is a separate workflow.
