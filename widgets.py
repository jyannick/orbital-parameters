from bokeh.models import InlineStyleSheet
from bokeh.models.widgets import Slider, Spinner
from bokeh.layouts import row


def build_orbital_parameter(title, css_class, start, end, step, value):
    slider = Slider(
        title=title,
        value=value,
        start=start,
        end=end,
        step=step,
        css_classes=["slider", f"{css_class}_slider"],
        stylesheets=[
            InlineStyleSheet(
                css=f"""
                :host {{
                    color: var(--{css_class});
                }}

                .noUi-connect {{
                    background-color: var(--{css_class}) !important;
                }}

                .noUi-base {{
                    background-color: var(--elements-background);
                }}
            """
            )
        ],
    )

    spinner = Spinner(
        low=start,
        high=end,
        value=value,
        step=step,
        width=80,
        css_classes=["spinner", f"{css_class}_spinner"],
        stylesheets=[
            InlineStyleSheet(
                css="""
            input {
                background-color: var(--elements-background) !important;
                color: var(--text);
            }
            """
            )
        ],
    )
    spinner.js_link("value", slider, "value")
    slider.js_link("value", spinner, "value")
    layout = row(slider, spinner, css_classes=[f"{css_class}_layout"])
    return (layout, slider)
