# 2. Name the committed version

[Lab directory](README.md) · [Main contents](../../CONTENTS.md)

Keywords: annotated tag, tag message, checkpoint.

Continue inside the repository from step 1.

```bash
git tag -a study-v1 -m "First observation checkpoint"
git tag --list
git show --no-patch study-v1
```

The list should include `study-v1`. The last command displays the tag details and the commit it identifies without a file patch.

| Part | Meaning | Why use it? |
| --- | --- | --- |
| `tag` | Work with names for specific points in history | Refer to a version without copying its hash |
| `-a` | Create an annotated tag | Store tagging information and a message |
| `study-v1` | The chosen tag name | Give this checkpoint a readable name |
| `-m` | Supply the annotation text | Explain the checkpoint without opening an editor |

This command does not create a new commit or a GitHub release. It does not upload anything.

If the tag already exists, inspect it instead of forcing a replacement. Repeating this command is not how you save the next version.

[Previous step](01-first-snapshot.md) · [Next step](03-move-the-branch.md)
