# Two working copies and one shared repository

[Table of contents](../../CONTENTS.md) · [Command dictionary](../../docs/command-dictionary.md)

Practice push, fetch, and integration without internet access or a GitHub account. Use Git 2.28 or newer and an editor. Start in a new empty folder outside an existing repository. Run the steps in order and track the directory named in each step.

1. [Create a remote on your own computer](01-create-local-remote.md)
2. [Create a second working copy](02-create-reader.md)
3. [Push a new observation](03-push-observation.md)
4. [Fetch without changing the working file](04-fetch-and-inspect.md)
5. [Apply the inspected change](05-fast-forward.md)
6. [Explain what moved and what stayed put](06-explain-the-boundaries.md)

## What the folders mean

| Folder | Role |
| --- | --- |
| shared.git | Bare repository receiving pushes |
| writer | Working copy where the observation changes |
| reader | Working copy that fetches and integrates it |

The two copies simulate collaboration; they are not two people. The states are fictional. You can later record an actual [game or visual-lab observation](../../docs/visual-learning-resources.md), but no purchase is needed.

If staging is unfamiliar, complete the [staging lab](../staging-lab/README.md) first. The finish condition here is explaining why fetch did not change reader's file but integration did. This lab does not create GitHub contributions; publishing to GitHub is a separate workflow.
