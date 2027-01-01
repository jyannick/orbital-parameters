from bokeh.models import CDSView, IndexFilter
from bokeh.plotting import figure

from colors import colors
from constants import GEOSTATIONARY_RADIUS, GEOSTATIONARY_SMA_RANGE


def create_plot(source, x, y, title, x_range, y_range):
    plot = figure(
        height=400,
        width=400,
        title=title,
        match_aspect=True,
        aspect_scale=1,
        tools="reset, wheel_zoom, pan",
        x_range=x_range,
        y_range=y_range,
        background_fill_color=colors["background"],
        border_fill_color=colors["elements-background"],
        outline_line_alpha=0,
    )
    plot.title.text_color = colors["text-dimmed"]
    plot.grid.visible = False
    plot.xaxis.fixed_location = 0
    plot.yaxis.fixed_location = 0
    plot.line(
        x,
        y,
        source=source,
        line_width=3,
        line_color=colors["orbit"],
    )
    plot.scatter(
        x,
        y,
        source=source,
        view=CDSView(filter=IndexFilter([0])),
        color=colors["satellite"],
        size=10,
    )
    
    return plot

def create_longi_plot(source, x, y, title):
    plot = figure(
        height=400,
        width=400,
        title=title,
        tools="reset, wheel_zoom, pan",
        y_range=[GEOSTATIONARY_RADIUS-10*GEOSTATIONARY_SMA_RANGE, GEOSTATIONARY_RADIUS+10*GEOSTATIONARY_SMA_RANGE],
        background_fill_color=colors["background"],
        border_fill_color=colors["elements-background"],
        outline_line_alpha=0,
    )
    plot.title.text_color = colors["text-dimmed"]
    plot.grid.visible = False
    plot.yaxis.visible = False    
    plot.xaxis.fixed_location = GEOSTATIONARY_RADIUS
    plot.line(
        x,
        y,
        source=source,
        line_width=3,
        line_color=colors["orbit"],
    )
    plot.scatter(
        x,
        y,
        source=source,
        view=CDSView(filter=IndexFilter([0])),
        color=colors["satellite"],
        size=10,
    )    
    return plot