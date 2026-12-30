from bokeh.layouts import column, gridplot
from bokeh.models import Div

import constants
import widgets

MAX_ECC=0.1
ECC_STEP=1e-3
MAX_INC=0.1
INC_STEP=1e-3

def create_geostationary_tab():
    # Set up widgets
        sma_widget, sma = widgets.build_orbital_parameter(
            title="a: semi-major axis (km)",
            value=42165.8,
            start=42000,
            end=43000,
            step=0.1,
            css_class="sma",
        )
        ex_widget, ex = widgets.build_orbital_parameter(
            title="ex: e*cos(Ω) (-)",
            value=0,
            start=-MAX_ECC,
            end=MAX_ECC,
            step=ECC_STEP,
            css_class="eccentricity",
        )
        ey_widget, ey = widgets.build_orbital_parameter(
            title="ey: e*sin(Ω) (-)",
            value=0.,
            start=-MAX_ECC,
            end=MAX_ECC,
            step=ECC_STEP,
            css_class="eccentricity",
        )

        ix_widget, ix = widgets.build_orbital_parameter(
            title="ix: i*cos(Ω+ω) (deg)",
            value=0,
            start=-MAX_INC,
            end=MAX_INC,
            step=INC_STEP,
            css_class="inclination",
        )
        iy_widget, iy = widgets.build_orbital_parameter(
            title="iy: i*sin(Ω+ω) (deg)",
            value=0,
            start=-MAX_INC,
            end=MAX_INC,
            step=INC_STEP,
            css_class="inclination",
        )
        lm_widget, lm = widgets.build_orbital_parameter(
            title="lm: mean longitude (deg)",
            value=0,
            start=-180,
            end=180,
            step=0.001,
            css_class="longitude",
        )


        # Set up layouts and add to document
        inputs = column(
            Div(text="<h2>Orbital Parameters</h2>"),
            sma_widget,
            ex_widget,
            ey_widget,
            ix_widget,
            iy_widget,
            lm_widget,
            sizing_mode="stretch_width",
            height=400,
            css_classes=["inputs"],
        )
        gridplots = gridplot(
            [
                [inputs],
            ],
            toolbar_options=dict(logo=None),
        )

        return gridplots