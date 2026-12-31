# Getting started with quiescent-dashboard

For your first day in this repo. You need no credentials: everything here runs on made-up figures.

**Which part is yours?**

- [Product manager](#product-manager): read the dashboard, then change a word in this guide. No terminal.
- [Designer](#designer): see the light, dark and narrow versions of the page, and find its styles. No terminal.
- [Developer](#developer): run the page, read the code and change it.

Each part ends with a card to pick from our [board](https://github.com/orgs/quiescent-app/projects/3), which only
team members can open.

First time in the data repos? Read
[how the three fit together](https://github.com/quiescent-app/quiescent-dbt/blob/main/docs/how-the-repos-fit-together.md).

## Product manager

You need a browser and a GitHub account that is in our organization.

### Open the dashboard

1. Sign in to GitHub. Without that, you cannot open the file in step 3.
2. Open the [runs of `ci` on `main`](https://github.com/quiescent-app/quiescent-dashboard/actions/workflows/ci.yml?query=branch%3Amain+event%3Apush)
   and click the newest one, at the top.
3. Scroll down to **Artifacts** and click `dashboard-demo.html`. The dashboard opens. It says "Sample data, not
   real figures" at the top.

The opened page has an address that works for ten minutes. After that, click the file again. To keep a copy, save
it from Chrome as **Webpage, HTML Only**, because a complete copy shows every chart twice.

GitHub keeps the file for 90 days. If the newest run is older, ask a developer to run `make page` and send you
the file.

### Answer three questions

Point at a chart or a cell to see the numbers behind it. Then check your answer under **Show the numbers**, in the
same box. The tables there are long, so scroll inside them.

| Question | Check it here |
| --- | --- |
| Product targets: which goals did we reach in the newest week? | The table lists one target after the other. In the first line of each target, is **Share** as high as **Goal**, or higher? |
| Product targets: how many of the articles saved in that week were opened within 7 days? | The first line of **Opened**. **Met** counts them, out of **Counted** |
| Retention: how many people of the bottom row were active in the last week shown? | The first line with their sign-up week. **Active** counts them, out of **New users** |

### Compare the words

Read the [glossary](https://github.com/quiescent-app/quiescent-dbt/blob/main/GLOSSARY.md) next to the
[PRD](https://docs.google.com/document/d/13Hx0XqjFG1XhwYFYgr-cLnXAVKiP9-_Hvx-ECPETC3M). Does a word mean
different things in the two? Then [open an issue](https://github.com/quiescent-app/quiescent-dbt/issues/new/choose).

### Change a word

1. Find a word in this guide that could be clearer. Click the pencil above the text, on the right, and change it.
2. Click **Commit changes...** and choose **Create a new branch for this commit and start a pull request**. Never
   commit to `main`.
3. Name the branch `docs/yourname/short-description` and click **Propose changes**.
4. Give the pull request the title `docs/yourname: short description` and fill in the template. A one-word
   change needs no issue, so delete `Closes #`. Click **Create pull request**.
5. The checks run by themselves. Once they are green, tick "The repo's checks pass" and ask a teammate for a
   review.

### Next

Pick a card from the board tab [Free: PMs](https://github.com/orgs/quiescent-app/projects/3/views/4). Assign
yourself and read [how we work](https://github.com/quiescent-app/.github/blob/main/CONTRIBUTING.md).

## Designer

1. [Open the dashboard](#open-the-dashboard) and try the [three questions](#answer-three-questions) on it.
2. Look at its other versions. In Chrome, press Cmd+Option+I and then Cmd+Shift+P. On Windows, press Ctrl+Shift+I
   and then Ctrl+Shift+P. Type a word and choose the command:

   | To get | Type | Choose |
   | --- | --- | --- |
   | The dark version | `dark` | **Emulate CSS prefers-color-scheme: dark** |
   | A narrow window | `device` | **Toggle device toolbar** |
   | A picture of the whole page | `full size` | **Capture full size screenshot** |

3. Find the styles. They are in [`dashboard.html`](../quiescent_dashboard/dashboard.html), under `<style>`.
   The colours come first, under `:root`: each has a light value and then a dark one. The lines and dots of the
   charts are set further down, in `drawTrend`.
4. Pick a card from the board tab [Free: designers](https://github.com/orgs/quiescent-app/projects/3/views/3).
   Assign yourself. Your design can be a picture in the issue, and a developer can build it.

Is your card about the first weeks, when many charts are empty? Ask a developer for a picture of
`make demo SAMPLE=first-weeks`.

## Developer

### Install

Open a terminal and install:

- [Git](https://git-scm.com/downloads) and `make`. On a Mac, `xcode-select --install` gives you both.
- [uv](https://docs.astral.sh/uv/getting-started/installation/), which installs Python and everything else.
  Open a new terminal afterwards, because the old one does not know `uv` yet.

These steps were tried on a Mac. On Windows, use
[WSL](https://learn.microsoft.com/windows/wsl/install), because the Makefile needs a Unix shell. Nobody has
tried that yet, so tell us how it goes.

### Run it

Start in the folder that holds
[all our repos](https://github.com/quiescent-app/quiescent-dbt/blob/main/docs/how-the-repos-fit-together.md#set-up-your-folder):

```bash
git clone https://github.com/quiescent-app/quiescent-dashboard.git
cd quiescent-dashboard
make demo
```

Your browser opens the dashboard. It says "Sample data, not real figures" at the top. Press Ctrl+C in the
terminal to stop it.

Point at a chart to see its numbers, and look up any word you do not know in the
[glossary](https://github.com/quiescent-app/quiescent-dbt/blob/main/GLOSSARY.md).

### Read these, in this order

1. [`sample/metrics.json`](../sample/metrics.json): all the data the page ever gets, in one long line. Let your
   editor format it first (**Format Document** in VS Code), but do not save that. Find `weekly_totals`,
   `weekly_targets`, `retention` and `domains`.
2. [`app.py`](../quiescent_dashboard/app.py): the server. It sends the page and that one file.
3. [`dashboard.html`](../quiescent_dashboard/dashboard.html): the whole page. Start at `start()` near the
   bottom, then read `drawTotals` and `drawTrend` above it.
4. [`test_app.py`](../tests/test_app.py): what the server promises. What the page draws has no tests yet.

### First tasks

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

### Next

Pick a card from the board tab [Free: developers](https://github.com/orgs/quiescent-app/projects/3/views/2). Assign
yourself and read [how we work](https://github.com/quiescent-app/.github/blob/main/CONTRIBUTING.md). A change people
can see needs before and after screenshots, taken with `make demo` and never on real figures. Run `make lint` and
`make test` before you open a pull request.
