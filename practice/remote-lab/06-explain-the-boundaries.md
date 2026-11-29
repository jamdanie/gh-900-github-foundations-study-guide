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
