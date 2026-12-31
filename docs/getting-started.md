# Getting started with quiescent-dashboard

For your first day in this repo, as a developer, designer or PM. You need no credentials: everything here runs
on made-up figures.

First time in the data repos? Read
[how the three fit together](https://github.com/quiescent-app/quiescent-dbt/blob/main/docs/how-the-repos-fit-together.md).

## Install

- [Git](https://git-scm.com/downloads) and `make`. On a Mac, `xcode-select --install` gives you both.
- [uv](https://docs.astral.sh/uv/getting-started/installation/), which installs Python and everything else.

These steps were tried on a Mac. On Windows, use
[WSL](https://learn.microsoft.com/windows/wsl/install), because the Makefile needs a Unix shell. Nobody has
tried that yet, so tell us how it goes.

## Run it

```bash
git clone https://github.com/quiescent-app/quiescent-dashboard.git
cd quiescent-dashboard
make demo
```

Your browser opens the dashboard. It says "Sample data, not real figures" at the top. Press Ctrl+C in the
terminal to stop it.

If you only want to look around, you can stop here. Point at a chart to see its numbers, and look up any word
you do not know in the [glossary](https://github.com/quiescent-app/quiescent-dbt/blob/main/GLOSSARY.md).

## Read these, in this order

1. [`sample/metrics.json`](../sample/metrics.json): all the data the page ever gets. Open it in your editor
   and find `weekly_totals`, `weekly_targets`, `retention` and `domains`.
2. [`app.py`](../quiescent_dashboard/app.py): the server. It sends the page and that one file.
3. [`dashboard.html`](../quiescent_dashboard/dashboard.html): the whole page. Start at `start()` near the
   bottom, then read `drawTotals` and `drawTrend` above it.
4. [`test_app.py`](../tests/test_app.py): what the server promises. The page itself has no tests yet.

## First tasks

Both are practice, so there is nothing to commit.

**Change the page**

1. Start `make demo` and leave it running.
2. In `quiescent_dashboard/dashboard.html`, find `const ACTIVITY` and change the title `'Saves'`.
3. Reload the browser. There is no build step, so your change is there.
4. Undo it with `git restore quiescent_dashboard`.

**Break a promise**

1. Run `make setup`, then `make test`. All tests pass.
2. In `quiescent_dashboard/app.py`, delete the line that starts with `app.add_middleware`.
3. Run `make test` again. `test_other_sites_cannot_reach_the_figures` fails.
4. Read the comment above the line you deleted. What could another website do without it?
5. Undo it with `git restore quiescent_dashboard`.

## Next

Pick an [open issue](https://github.com/quiescent-app/quiescent-dashboard/issues) and read
[how we work](https://github.com/quiescent-app/.github/blob/main/CONTRIBUTING.md). A change people can see
needs before and after screenshots, taken with `make demo` and never on real figures. Run `make lint` and
`make test` before you open a pull request.
