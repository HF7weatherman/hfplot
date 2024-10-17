# -- smoothing and saving
#if dim == 'fk':
#    power = smooth_wk_121(power, n_smooth)
#    power = power.squeeze().chunk('auto').persist()
#
#    pow_outfile = Path(f'{exp}_{var}_spc_power_{dim}_post_avg_smoothed.nc')
#    power.to_netcdf(path=pow_outpath/pow_outfile)
        
        
# =============================================================================
#                      I M P O R T   P A C K A G E S
# =============================================================================
# -- system packages
import sys
import os
from pathlib import Path

# -- set project directory
prj_dir = Path(os.environ['PRJ_DIR'])
sys.path.append(f'{str(prj_dir)}/lib')

# -- data management packages
import numpy as np
import xarray as xr
import dask.array as dr

# -- plotting packages
import matplotlib as mpl
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import matplotlib.colors as colors
import matplotlib.dates  as mdates
import seaborn as sns
import cmocean
import cartopy as cart
import cartopy.crs as ccrs

# -- selfwritten packages
import hf_functions as hffun
import hf_definitions as hfdef
import hf_attributes as hfatt
import hf_plotting as hfplt


# =============================================================================
#                       H E L P I N G   F U N C T I O N S
# =============================================================================
def add_ref_axis(axis, coord, loc='bottom', labeling=True):
    if coord == 'f_inv':
        trans_fun = lambda f: (2 * np.pi) / (f * 86400)
        newticks = {'major': [10, 1, 0.1, 0.01],
                    'minor': [70, 60, 50, 40, 30, 20, 9, 8, 7, 6, 5, 4, 3, 2,
                              0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2, 0.09,
                              0.08, 0.07, 0.06, 0.05, 0.04, 0.03, 0.02]}
        xlabel2 = 'period / d'
        
    elif coord == 'f':
        hffun.print_error("Not yet specified!")
        
    elif coord == 'k_inv':
        trans_fun = lambda k: (2 * np.pi) / (k * 1000)
        newticks = {'major': [10000, 1000, 100, 10],
                    'minor': [40000, 30000, 20000, 9000, 8000, 7000,
                              6000, 5000, 4000, 3000, 2000, 900, 800,
                              700, 600, 500, 400, 300, 200, 90, 80, 70]}
        xlabel2 = 'wavelength / km'
        
    elif coord == 'k':   
        trans_fun = lambda k: (2 * np.pi * hfdef.R_earth) / (k * 1000)
        newticks = {'major': [10000, 1000, 100, 10],
                    'minor': [30000, 20000, 10000, 9000, 8000, 7000,
                              6000, 5000, 3000, 2000, 1000, 900, 800,
                              700, 600, 500, 300, 200, 100, 90, 80,
                              70, 60, 50, 40, 30, 20, 10]}
        xlabel2 = 'Zonal wavelength / km'
        
    else:
        hffun.print_error(text='No valid coordinate specified!')
    
    newtickpos = {'major': [trans_fun(x) for x in newticks['major']],
                  'minor': [trans_fun(x) for x in newticks['minor']]}
    if labeling:
        return hfplt.add_2nd_xaxis(axis, newtickpos, newticks, xlabel2,
                                   log=True, loc=loc)
    else:
        return hfplt.add_2nd_xaxis(axis, newtickpos, {'major': [], 'minor': []},
                                   None, log=True, loc=loc)

    
# =============================================================================
#                  1 D   P L O T T I N G   F U N C T I O N S
# =============================================================================
def plt_1d_spc_comp_exp(dset, var, xlabel, ylabel, xlimit, ylimit, suptitle,
                        outpath, outfile):
    """Plots 1d spectra along a user-given dimension (f or k)"""
    fig, axis = hfplt.init_fig(style=None, asprat=(6, 5), spine=False,
                               offset_x=10, offset_y=10)
    
    for exp in list(dset.keys()):
        axis[0, 0].plot(dset[exp][var[0]], dset[exp][var[1]],
                        label=hfatt.exp_att[exp].label,
                        color=hfatt.exp_att[exp].color,
                        ls=hfatt.exp_att[exp].ls,
                        lw=hfatt.exp_att[exp].lw)
    
    # pl[i] = axis.plot(x, x**(-5/3), ls='--', color='k', label='k$^{-5/3}$')
    axis[0, 0].set_xscale('log')
    axis[0, 0].set_yscale('log')
    axis[0, 0].legend(frameon=False, loc=0)
    axis = hfplt.set_label(axis, xlabel, ylabel)
    axis = hfplt.set_limit(axis, xlimit, ylimit)
    axis2 = add_ref_axis(axis[0, 0], var[0])
    
    fig = hfplt.set_title(fig, suptitle, pad=0.5, rect=[0, 0, 1, 0.95])
    hfplt.save_plot(outpath, outfile)
    
    
# =============================================================================
# function plt_2d_power_spectrum(): Plots a 2-dimensional power spectrum.
# -----------------------------------------------------------------------------
def plt_2d_power_spectrum(dset, var, xlabel, ylabel, xlimit, ylimit, cmap,
                          clabel, levels, suptitle, disp_line, outpath,
                          outfile, style='paper', contourf=True):
    
    fig, axis = hfplt.init_fig(style=None, asprat=(6, 5), spine=False)

    if contourf:
        pl = axis[0, 0].contourf(dset['k'], dset['f'], dset,
                                 cmap=cmap, levels=levels, extend='both')
    else:
        pl = axis[0, 0].pcolormesh(dset['k'], dset['f'], dset,
                                   cmap=cmap, vmin=levels[0], vmax=levels[-1])
    
    axis = hfplt.plt_vline(axis, x=0.0, ls=':', color='black', lw=0.8)
    
    if disp_line[0] == 'GW':
        for c in disp_line[1]:
            f = create_disp_curve_c(dset['k'], c, disp_line[0])
            axis[0, 0].plot(dset['k'], f, lw=0.8, ls='--', color='k')
            #axis[0, 0].annotate(f'{c}$\,$m$\,$s$^{-1}$', (,ylimit[1]))
    plt.colorbar(pl, orientation='vertical', label=clabel, extend='both')
    axis = hfplt.set_label(axis, xlabel, ylabel)
    axis = hfplt.set_limit(axis, xlimit, ylimit)
    fig = hfplt.set_title(fig, suptitle, pad=0.5, rect=[0, 0, 1, 0.9])
    hfplt.save_plot(outpath, outfile)
                 
    
def create_disp_curve_c(k, c, wave='GW'):
    if wave == 'GW':
        return c * (k/hfdef.R_earth) * (86400/(2.*np.pi))
    else:
        hffun.print_error('Please provide valid wave type!')
    
    
def create_dispersion_curves(Ahe):
    ## -- Basic settings
    nWaveType      = 6
    nPlanetaryWave = 1025
    nEquivDepth    = Ahe.shape[0]

    #-- Set some fields
    Afreq = np.NaN * np.ones([nWaveType, nEquivDepth, nPlanetaryWave])
    Apzwn = Afreq

    #-- Set latitude to equator
    rlat  = 0

    #-- Get constants and rewrite them to save writing work
    pi    = np.pi
    re    = hfdef.R_earth
    g     = hfdef.g
    omega = hfdef.omega
    ll    = 2. * pi * re * np.cos(abs(rlat))
    Beta  = 2. * omega * np.cos(abs(rlat)) / re

    #-- Value to set into empty fields
    fillval = np.NaN

    #-- Set range of resolved planetary wave numbers
    Max = (nPlanetaryWave-1) / 2
    wellenzahl = np.arange(Max, -Max-1, -1)

    # Loop over wave types
    for ww in np.arange(0, nWaveType):

        # Loop over equivalent depths
        for ed in np.arange(0, nEquivDepth):
            he = Ahe[ed]
            #T = 1./sqrt(Beta)*(g*he)^(0.25)
            #L = (g*he)^(0.25)/sqrt(Beta)

            # Loop over planetary wave number
            for wn in np.arange(0, nPlanetaryWave):
                #s  = -20.*(wn)*2./(nPlanetaryWave) + 20
                s  = wellenzahl[wn]
                k  = 2. * pi * s / ll
                #kn = k*L


                #           A N T I - S Y M M E T R I C   C U R V E S
                #=================================================================
                #-- MRG wave
                #=================================================================
                if (ww == 0):
                    if (k < 0):
                        delt = np.sqrt(1. + (4. * Beta) / (k**2 * np.sqrt(g * he)))
                        deif = k * np.sqrt(g * he) * (0.5 - 0.5 * delt)
                    elif (k == 0):
                        deif = np.sqrt(np.sqrt(g * he) * Beta)
                    elif (k > 0):
                        deif = fillval

                #=================================================================
                #-- n=0 IG wave
                #=================================================================
                if (ww == 1):
                    if (k < 0):
                        deif = fillval
                    elif (k == 0):
                        deif = np.sqrt(np.sqrt(g * he) * Beta)
                    elif (k > 0):
                        delt = np.sqrt(1. + (4.0 * Beta) / (k**2 * np.sqrt(g * he)))
                        deif = k * np.sqrt(g * he) * (0.5 + 0.5 * delt)

                #=================================================================
                #-- n=2 IG wave
                #=================================================================
                if (ww == 2):
                    n = 2
                    delt = (Beta * np.sqrt(g * he))
                    deif = np.sqrt((2. * n + 1.) * delt + (g * he) * k**2)

                    # do some corrections to the above calculated frequency...
                    i = 0
                    while i in range(0, 5):
                        deif = np.sqrt((2. * n + 1.) * delt +
                                       g * he * k**2 +
                                       g * he * Beta * k / deif)
                        i = i + 1


                #                 S Y M M E T R I C   C U R V E S
                #=================================================================
                #-- n=1 ER wave
                #=================================================================
                if (ww == 3):
                    n = 1
                    if (k < 0):
                        delt = (Beta / np.sqrt(g * he)) * (2. * n+1.)
                        deif = -Beta * k / (k**2 + delt)
                        #cer(wn,ed)=deif/k;
                    else:
                        deif = fillval

                #=================================================================
                #-- Kelvin wave
                #=================================================================
                if (ww == 4):
                    deif = k * np.sqrt(g*he)

                #=================================================================
                #-- n=1 IG wave
                #=================================================================
                if (ww == 5):
                    n = 1
                    delt = (Beta * np.sqrt(g * he))
                    deif = np.sqrt((2. * n+1.) * delt + (g * he) * k**2)

                    # do some corrections to the above calculated frequency...
                    i = 0
                    while i in range(0, 5):
                        deif = np.sqrt((2. * n+1.) * delt +
                                       g * he * k**2 +
                                       g * he * Beta * k / deif)
                        i = i + 1

                eif  = deif # + k*U since  U=0.0
                #P    = 2.*pi/(eif*24.*60.*60.)
                #dps  = deif/k
                #R    = L
                #Rdeg = (180.*R)/(pi*6.37e6)
                Apzwn[ww, ed, wn] = s

                if not (deif == fillval):
                    P = 2. * pi / (eif * 24. * 60. * 60.)
                    Afreq[ww, ed, wn] = 1./P
                else:
                    Afreq[ww, ed, wn] = fillval
                
    return Afreq, wellenzahl