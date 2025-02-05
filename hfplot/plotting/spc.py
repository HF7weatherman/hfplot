# -- import packages
import xarray as xr
import numpy as np
from matplotlib.axes import Axes
import hfplot.figure.figure as hffig
import cmocean as cmo
from hfplot.plotting import plot_comp_plot, plot_contourf

R_EARTH = 6371220.   #[m]; Earth radius
GRAVITY = 9.80665    #[m*s^-2]; Gravity at 45 deg lat used by the WMO
SEC_PER_DAY = 86400. #[s]; Seconds per day


# ==============================================================================
#                             PLOTTING FUNCTIONS
# ==============================================================================
def plot_spectrum_1d_comp(*args, **kwargs):
    """Plots 1d spectra along a user-given dimension (f or k)"""
    fig, axis1 = plot_comp_plot(*args, log=(True, True), **kwargs)
    axis2 = _add_ref_axis(axis1[0, 0], vars[0])
    return fig, axis1, axis2


def plot_spectrum_2d(
        dset: xr.DataArray, vars: tuple, labels: tuple, limits: tuple,
        clabel: str , levels, title, disp_curve: str=None, **kwargs
        ):
    coords = ('k', 'f')
    cmap = cmo.cm.thermal
    labels = ('Zonal wavenumber', 'Frequency / day$^{-1}$')
    fig, axis = plot_contourf(
        dset, coords, vars, levels, cmap, limits, labels, clabel, title,
        **kwargs
        )
    
    axis = hffig.plt_vline(axis)
    if disp_curve[0] == 'GW':
        for c in disp_curve[1]:
            f = _create_disp_curve_c(dset['k'], c, disp_curve[0])
            axis[0, 0].plot(dset['k'], f, lw=0.8, ls='--', color='k')
    
    return fig, axis


# ==============================================================================
#                             UTILITY FUNCTIONS
# ==============================================================================
def _add_ref_axis(
        axis: Axes, coord: str, loc: str='bottom', labeling: bool=True
        ):
    if coord == 'k_inv':
        trans_fun = lambda k: (2 * np.pi) / (k * 1000)
        newticks = {'major': [10000, 1000, 100, 10],
                    'minor': [40000, 30000, 20000, 9000, 8000, 7000, 6000, 5000,
                              4000, 3000, 2000, 900, 800, 700, 600, 500, 400,
                              300, 200, 90, 80, 70],
                              }
        xlabel = 'zonal wavelength / km'
        
    elif coord == 'k':   
        trans_fun = lambda k: (2 * np.pi * R_EARTH) / (k * 1000)
        newticks = {'major': [10000, 1000, 100, 10],
                    'minor': [30000, 20000, 10000, 9000, 8000, 7000,
                              6000, 5000, 3000, 2000, 1000, 900, 800,
                              700, 600, 500, 300, 200, 100, 90, 80,
                              70, 60, 50, 40, 30, 20, 10],
                              }
        xlabel = 'zonal wavelength / km'

    elif coord == 'f_inv':
        trans_fun = lambda f: (2 * np.pi) / (f * SEC_PER_DAY)
        newticks = {
            'major': [10, 1, 0.1, 0.01],
            'minor': [70, 60, 50, 40, 30, 20, 9, 8, 7, 6, 5, 4, 3, 2, 0.9, 0.8,
                      0.7, 0.6, 0.5, 0.4, 0.3, 0.2, 0.09, 0.08, 0.07, 0.06,
                      0.05, 0.04, 0.03, 0.02],
                      }
        xlabel = 'period / d'
        
    else:
        raise ValueError(
            "No valid coordinate specified! Valid coordinates are 'k', " +
            "'k_inv', and 'f_inv'."
            )
    
    newtickpos = {
        'major': [trans_fun(x) for x in newticks['major']],
        'minor': [trans_fun(x) for x in newticks['minor']]
        }
    if labeling:
        return hffig.add_2nd_xaxis(
            axis, newtickpos, newticks, xlabel, log=True, loc=loc,
            )
    else:
        return hffig.add_2nd_xaxis(
            axis, newtickpos, {'major': [], 'minor': []}, None, log=True,
            loc=loc,
            )


def _create_disp_curve_c(k, c, wave='GW'):
    if wave == 'GW':
        return c * (k/R_EARTH) * (SEC_PER_DAY/(2.*np.pi))
    else:
        raise ValueError("Please provide valid wave type!")