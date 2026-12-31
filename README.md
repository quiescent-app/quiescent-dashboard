# quiescent-dashboard

Shows how Quiescent grows and how people use it: users, weekly activity, the PRD's targets, retention, and
the sites articles come from. It runs on your own machine and opens in the browser.

**New here?** Start with [getting started](docs/getting-started.md), or see
[how the three data repos fit together](https://github.com/quiescent-app/quiescent-dbt/blob/main/docs/how-the-repos-fit-together.md).

## Open it

You need [uv](https://docs.astral.sh/uv/getting-started/installation/) and `make`.

1. `make demo` opens the dashboard on made-up figures. No credentials needed.
2. For the real figures, `cp .env.example .env` and fill it in. Quiescent's AWS admin has the
   values once the [production setup](https://github.com/quiescent-app/quiescent-data-pipelines#production-setup)
   is done.
3. `make dashboard`

Reload the page to get the newest figures. They change each time the daily job runs.

Also on made-up figures:

- `make demo SAMPLE=first-weeks` shows the first weeks after launch, when most charts are still empty.
- `make page` writes the page to `dashboard-demo.html`, one file that opens without a server. Every run of
  [ci](https://github.com/quiescent-app/quiescent-dashboard/actions/workflows/ci.yml) has it under Artifacts.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/dashboard-dark.png">
  <img src="docs/dashboard-light.png" alt="The dashboard on made-up figures">
</picture>

## Read it

- What each word means: the [glossary](https://github.com/quiescent-app/quiescent-dbt/blob/main/GLOSSARY.md)
  of quiescent-dbt.
- How each target is counted:
  [The PRD's targets](https://github.com/quiescent-app/quiescent-dbt#the-prds-targets).
- Apart from the user counts under Growth, nothing is shown about fewer than 5 people. In the first weeks
  many charts are empty for that reason.
- You cannot look up one person here. The file behind the page holds weekly totals and nothing else.
  [Why](https://github.com/quiescent-app/quiescent-dbt/blob/main/docs/adr/0001-only-totals-leave-the-daily-job.md).

## When something is off

- **The date at the top is red.** The daily job has not run for 2 days or more. That is normal
  while the job is started by hand. Once its nightly schedule is on, look under Actions in
  [quiescent-data-pipelines](https://github.com/quiescent-app/quiescent-data-pipelines/actions).
- **`The figures did not load`.** The message names the address it tried. Check it and the two keys in `.env`.
- **`address already in use`.** Something else runs on port 8000: `make dashboard ARGS="--port 8001"`.

## Change it

[`app.py`](quiescent_dashboard/app.py) hands the page one file, `metrics.json`.
[`dashboard.html`](quiescent_dashboard/dashboard.html) draws it, with no build step and no libraries.

To show a new figure, add it to quiescent-dbt first. Then run `make build` there, copy its
`data/metrics.json` over `sample/metrics.json`, draw it here, and take the two pictures in `docs/` again.
Make `sample/first-weeks.json` the same way, with `WEEKS = 3` and `signups = [1, 2, 4]` in quiescent-dbt's
`scripts/sample_data.py`. Then undo that change.

`make test` and `make lint` run on every pull request.
