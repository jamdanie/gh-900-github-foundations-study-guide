# Push a new observation

[Lab menu and setup](README.md)

## Try it

In writer/report.txt replace the text with `State: disconnected`. This is fictional exercise data. Save it and run from writer:

```sh
git add report.txt
git diff --staged
git commit -m "Record simulated disconnection"
git push origin main
cd ../reader
```

Open reader/report.txt before fetching.

## Check the result

Reader still contains the connected state. Pushing from writer updates shared.git; it does not automatically edit the other clone's working file.

Before moving on, explain the result in your own words. If it differs, check the current directory, saved file, and Git status.

References: [fetch](https://git-scm.com/docs/git-fetch), [push](https://git-scm.com/docs/git-push), [merge](https://git-scm.com/docs/git-merge). Reviewed November 29, 2026.
