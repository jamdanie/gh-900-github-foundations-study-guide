# 3. Find a task hidden by a Project filter

[Mission directory](README.md) · [Main contents](../../CONTENTS.md)

Keywords: Project, filter, AND, OR, view.

The fictional Project contains these four items. The same data is available as [sample-items.csv](sample-items.csv) for reading in a spreadsheet; it is not an automatic GitHub import file.

| Title | Label | Status |
| --- | --- | --- |
| Explain rack diagram | documentation | Todo |
| Correct caption | documentation | In progress |
| Fix broken navigation | bug | In progress |
| Add banner | design | Done |

## Play offline

From the repository root, run the following with Python 3.11 or newer. The game reads the four fictional rows above from the CSV. It works without a GitHub account, network connection, or extra packages.

```sh
python scripts/board_game.py
```

For each filter, enter all matching row numbers separated by spaces. Use `none` for an empty view or `q` to quit. The names and fields stay visible in the initial table. If you chose too many rows, the game names the field that excluded each extra item. If you missed a match, it names the missing item.

For example, both documentation rows match the first filter. Enter `1 2` in the standard order. Then try the narrower filter and explain which field changed your answer. Each round earns one point for the exact set. No points are deducted for invalid input.

Replay with `python scripts/board_game.py --shuffle` to change both row numbers and question order. Finish when you can explain an empty result and a multiple-label result. The game models six preset filters on single-label items. It never writes to the CSV or changes a real Project.

## Practice missed filters

Run `python scripts/board_game.py --shuffle --retry-missed`. Finish all six filters to replay only the ones you missed. The second score is separate. The rows keep their numbers during the retry, so you can check the same evidence. Quitting ends the session immediately.

If you selected a row that should be hidden, name the field that ruled it out. If you skipped a visible row, explain why every condition matched. Afterward, try the [board evidence drill](../visual-drills/02-read-a-task-board.md) to decide whether a visible item is actually complete.

## Predict before filtering

Which items should these Project filters show?

| Filter | Your prediction |
| --- | --- |
| `label:documentation` | Name the matching rows |
| `label:documentation status:"In progress"` | Apply both conditions |
| `label:documentation,bug` | Match either label |

**Worked answers:** The first matches Explain rack diagram and Correct caption. The second matches only Correct caption. The third matches the first three rows.

Different filter fields combine as AND. Multiple comma-separated values within the same field act as OR. Use the field values that actually exist in your Project.

## Try it

Use a sandbox Project with equivalent items and labels, or cover the answer paragraph and filter the supplied table by hand. If you use GitHub, type a filter into the view's filter field, compare the result, then clear it to inspect all items again.

Removing an item from the visible result by filtering does not delete it. Before reporting a missing task, inspect the active view and its filters.

**Changed scenario:** Someone changes Correct caption to Done while your view still filters for In progress. Why did it disappear?

**Answer:** It no longer meets the Status condition. Clear the filter or inspect a view that includes Done before assuming the item was deleted.

Finish when you can explain every included and excluded row.

Source: [Filtering projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/filtering-projects).

[Previous mission](02-plan-a-milestone.md) · [Next mission](04-artifact-or-cache.md)
