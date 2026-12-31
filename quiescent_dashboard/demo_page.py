"""Write dashboard-demo.html, the page with the made-up figures inside.

    python -m quiescent_dashboard.demo_page

It opens from disk, without a server. The figures are always those in sample/,
whatever $QUIESCENT_METRICS says, because everybody can download the result.
"""

from pathlib import Path

PAGE = Path(__file__).with_name("dashboard.html")
SAMPLE = Path(__file__).parents[1] / "sample/metrics.json"


def with_figures(figures: str) -> str:
    # A site name with </script> in it would end the script. JSON reads \u003c as "<".
    figures = figures.replace("<", r"\u003c")
    answer = (
        f"<script>\nwindow.fetch = async () => Response.json({figures});\n</script>\n"
    )
    return PAGE.read_text().replace("<script>", answer + "<script>", 1)


def main() -> None:
    file = Path("dashboard-demo.html")
    file.write_text(with_figures(SAMPLE.read_text()))
    print(f"Wrote {file}. Open it in a browser.")


if __name__ == "__main__":
    main()
