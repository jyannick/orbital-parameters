from pathlib import Path

from bokeh.events import DocumentReady
from bokeh.io import curdoc
from bokeh.layouts import column, gridplot
from bokeh.models import CustomJS, DatetimePicker, Div

from constants import GEOSTATIONARY_RADIUS, GEOSTATIONARY_SMA_RANGE
from geostationary import datasources, plots
import widgets

HERE=Path(__file__).parent

MAX_ECC=0.001
ECC_STEP=1e-5
MAX_INC=0.1 # deg
INC_STEP=1e-3 # deg

def create_geostationary_tab():
    # Set up widgets
        date_widget = DatetimePicker(
                title="Initial date",
                value="2027-01-01T00:00:00",
                min_date="1980-01-01T00:00:00",
                max_date="2100-01-01T00:00:00",
        )
        sma_widget, sma = widgets.build_orbital_parameter(
            title="a: semi-major axis (km)",
            value=GEOSTATIONARY_RADIUS,
            start=GEOSTATIONARY_RADIUS-GEOSTATIONARY_SMA_RANGE,
            end=GEOSTATIONARY_RADIUS+GEOSTATIONARY_SMA_RANGE,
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
        geo_longi_widget, geo_longi = widgets.build_orbital_parameter(
            title="geographical longitude (deg)",
            value=0,
            start=-180,
            end=180,
            step=0.001,
            css_class="longitude",
        )
        cr_widget, cr_area_to_mass = widgets.build_orbital_parameter(
            title="cr * area / mass (m²/kg)",
            value=0.026,
            start=0.,
            end=0.1,
            step=0.001,
            css_class="eccentricity",
        )

        plot_ecc = plots.create_plot(
                datasources.orbital_parameters,
                "ex",
                "ey",
                "eccentricity plane",
                x_range=[-MAX_ECC, MAX_ECC],
                y_range=[-MAX_ECC, MAX_ECC],
        )

        plot_incli = plots.create_plot(
                datasources.orbital_parameters,
                "ix",
                "iy",
                "inclination plane (deg)",
                x_range=[-2*MAX_INC, 2*MAX_INC],
                y_range=[-MAX_INC, 3*MAX_INC],
        )

        plot_sma = plots.create_longi_plot(
                        datasources.orbital_parameters,
                        "geo_longitude",
                        "sma",
                        "Longitude (deg) and radius",
                )


        # Set up callbacks
        with open(HERE / "callback.js", "r") as f:
            sliders_callback_code = f.read()

        callback_args = dict(
            sma=sma,
            ex=ex,
            ey=ey,
            ix=ix,
            iy=iy,
            geo_longitude=geo_longi,
            date=date_widget,
            cr_area_to_mass=cr_area_to_mass,
            orbital_parameters=datasources.orbital_parameters,
        )

        for w in [sma, ex, ey, ix, iy, geo_longi, date_widget, cr_area_to_mass]:
            w.js_on_change(
                "value", CustomJS(args=callback_args, code=sliders_callback_code)
            )

        # Set up layouts and add to document
        inputs = column(
            date_widget,
            sma_widget,
            ex_widget,
            ey_widget,
            ix_widget,
            iy_widget,
            geo_longi_widget,
            cr_widget,
            sizing_mode="stretch_width",
            height=400,
            css_classes=["inputs"],
        )
        gridplots = gridplot(
            [
                [inputs, plot_ecc, plot_incli],
                [Div(), plot_sma]
            ],
            toolbar_options=dict(logo=None),
        )

        curdoc().js_on_event(
            DocumentReady, CustomJS(args=callback_args, code=sliders_callback_code)
        )
        return gridplots