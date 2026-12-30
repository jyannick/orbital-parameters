from bokeh.io import curdoc
from bokeh.layouts import layout
from bokeh.models import Div, GlobalImportedStyleSheet, InlineStyleSheet, TabPanel, Tabs

from bokeh.plotting import save, output_file

from geostationary.layout import create_geostationary_tab
from keplerian.layout import create_keplerian_tab


def main(output: str) -> None:
    title = Div(
        text="""
        <h1>Orbit visualization</h1>
    """,
        sizing_mode="stretch_width",
    )
    footnote = Div(
        text="""
    <a href="https://github.com/jyannick/orbital-parameters">
        View project page on GitHub
    </a>
    """,
        css_classes=["footnote"],
        stylesheets=[
            InlineStyleSheet(
                css="""
    :host {
    margin: 0 auto;
    }
    a {
    display: block;
    width: 100%;
    text-align: center !important;
    color: var(--text-dimmed);
    font-size: small;
    }
    """
            )
        ],
    )
    plots_tabs = Tabs(
        tabs=[
            TabPanel(child=create_keplerian_tab(), title="Keplerian parameters"),
            TabPanel(
                child=create_geostationary_tab(),
                title="Geostationary-adapted parameters",
            ),
        ]
    )

    doc = curdoc()
    doc.add_root(
        layout(
            title,
            plots_tabs,
            footnote,
            stylesheets=[GlobalImportedStyleSheet(url="style.css")],
        )
    )

    output_file(output)
    save(doc, title="Orbital Parameters Visualization")
    print(f"Generated file {output}")


if __name__ == "__main__":
    main("index.html")
