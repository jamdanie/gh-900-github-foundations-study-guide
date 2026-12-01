# Explain the pause and recovery

[Lab menu](README.md)

## Try it

Compare your results with this table:

| Point | Tracked edit | New sketch | Stash entries |
| --- | --- | --- | --- |
| Before stashing | In working file | In working folder | 0 |
| Default push | Saved in stash | Still in folder | 1 |
| First apply | Back in file | Still in folder | 1 |
| Push with -u | Saved in newest stash | Saved in newest stash | 2 |
| Second apply | Back in file | Back in folder | 2 |

Explain why the newest stash is the one applied by default.

## Expected result

This local pause is not a backup on GitHub. If applying a stash reports conflicts in another situation, stop and inspect before committing. The exercise avoids conflicting edits so you can first learn the ordinary sequence.

Explain what is in the working folder and what is saved before moving on. Source: [Git stash documentation](https://git-scm.com/docs/git-stash), reviewed December 1, 2026.
