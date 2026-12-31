"""quiescent_dashboard/demo_page.py: the page with the made-up figures inside."""

import json
import re
import runpy
from pathlib import Path

import pytest

from quiescent_dashboard import demo_page

ROOT = Path(__file__).parents[1]


def scripts(page: str) -> list[str]:
    # A browser ends a script at the first </script>, even inside a site name.
    return re.findall("<script>(.*?)</script>", page, re.DOTALL)


def figures_in(script: str) -> dict:
    return json.loads(re.search(r"\{.*\}", script, re.DOTALL)[0])


@pytest.fixture
def page(monkeypatch, tmp_path):
    """What `make page` writes on a machine that is set up for the real figures."""
    real = tmp_path / "real.json"
    real.write_text('{"is_sample": false}')
    monkeypatch.setenv("QUIESCENT_METRICS", str(real))
    monkeypatch.chdir(tmp_path)
    # The whole module and not only main(), because its constants are set on import.
    runpy.run_path(demo_page.__file__, run_name="__main__")
    return Path("dashboard-demo.html").read_text()


def test_page_carries_the_sample_and_never_the_real_figures(page):
    sample = json.loads((ROOT / "sample/metrics.json").read_text())
    assert figures_in(scripts(page)[0]) == sample


def test_real_figures_in_sample_are_refused(monkeypatch, tmp_path):
    real = tmp_path / "metrics.json"
    real.write_text('{"is_sample": false}')
    monkeypatch.setattr(demo_page, "SAMPLE", real)
    monkeypatch.chdir(tmp_path)
    with pytest.raises(SystemExit, match="does not say it is a sample"):
        demo_page.main()
    assert not Path("dashboard-demo.html").exists()


def test_page_asks_no_server(page):
    # The page's own script is untouched. The one before it answers its fetch().
    answer, own = scripts(page)
    assert answer.strip().startswith("window.fetch = async () => Response.json({")
    assert [own] == scripts((ROOT / "quiescent_dashboard/dashboard.html").read_text())


def test_a_site_name_cannot_end_the_script():
    figures = {"domains": [{"domain": "</script><script>alert(1)</script>"}]}
    answer, _ = scripts(demo_page.with_figures(json.dumps(figures)))
    assert figures_in(answer) == figures
