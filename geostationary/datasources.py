import numpy as np

from bokeh.models import ColumnDataSource

N = 90

orbital_parameters = ColumnDataSource(data=dict(
    ex=np.zeros(N),
    ey=np.zeros(N),
    ix=np.zeros(N),
    iy=np.zeros(N),
    sma=np.zeros(N),
    geo_longitude=np.zeros(N),
))