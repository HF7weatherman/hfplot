# ==============================================================================
#                      I M P O R T   P A C K A G E S
# ==============================================================================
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
import cartopy as cart
import cartopy.crs as ccrs

# -- selfwritten packages
import hf_functions as hffun
import hf_definitions as hfdef
import hf_attributes as hfatt
import hf_tem as hftem


# ==============================================================================
#         M E D I U M   L E V E L   P L O T T I N G   F U N C T I O N S
# ==============================================================================
def hf_contourf(axis, X, Y, Z, linelev=None, **kwargs):
    """Creates a contourf plot with zero line."""
    if Z.shape[0] == X.shape[0]:
        Z = Z.transpose()
    pl = axis.contourf(X, Y, Z, **kwargs)
    if linelev:
        axis.contour(X, Y, Z, levels=linelev, colors='black', linewidths=0.5)

    return axis, pl


def hf_contour(axis, X, Y, Z, levels, color='black', linelev=None,
               lw=(1.2, 1.8), ls=None, clabel=False):
    """Creates a contour plot with thicker zero line."""
    if Z.shape[0] == X.shape[0]:
        Z = Z.transpose()
    pl0 = axis.contour(X, Y, Z, linewidths=lw[0], linestyles=ls,
                       colors=color, levels=levels)

    if linelev:
        pl1 = axis.contour(X, Y, Z, linewidths=lw[1], linestyles=ls,
                           colors=color, levels=linelev)

    if clabel:
        plt.clabel(pl0, inline=True, fmt='%1.0f')

    if linelev and clabel:
        plt.clabel(pl1, inline=True, fmt='%1.0f')

    return axis, pl0


# ==============================================================================
#         H I G H   L E V E L   P L O T T I N G   F U N C T I O N S
# ==============================================================================
def plt_contourf(dset, var, coords, clabel, level, cmap, extend, xlabel, ylabel,
                 xlimit, ylimit, suptitle, outpath, outfile, save=True):
    """
    Creates a crossection of one experiment.
    INPUT:
        dset: xarray containing the data to be plotted.
        var: Tuple of variables to plot. First element: Contourf variable
                                         Second element: Contour variable
        plt_settings: Dictionary containing all relevant plot settings.
        coords: Tuple of coordinates to use as axes. First element: X-axis
                                                     Second element: Y-axis
    """
    fig, axes = init_fig(style=None, asprat=(6, 3.375), spine=True, offset_x=0,
                            offset_y=0)
    
    # -- filled contour plot
    axes[0, 0], pl = hf_contourf(axes[0, 0], dset[coords[0]], dset[coords[1]],
                                 dset[var[0]],
                                 levels=level[0], cmap=cmap, extend=extend)
    fig.colorbar(pl, ax=axes[0, 0], orientation='vertical', label=clabel)

    # -- overlayed contour plot
    if var[1]:
        axes[0, 0], pl1 = hf_contour(axes[0, 0],
                                     dset[coords[0]], dset[coords[1]],
                                     dset[var[1]],
                                     levels=level[1], linelev=[0], clabel=True)

    axes[0, 0].set_title(suptitle)

    # -- make plot nice
    if coords[0] == 'time':
        fig.autofmt_xdate()
        axes[0, 0].xaxis.set_major_formatter(mdates.DateFormatter('%d. %b'))
    axes = set_label(axes, xlabel, ylabel)
    axes = set_limit(axes, xlimit, ylimit)

    save_plot(outpath, outfile) if save else plt.show()
    
    
    
def plt_comp_contourf(dset, var, coords, clabel, level, cmap, del_cmap,
                      del_level, xlabel, ylabel, xlimit, ylimit, suptitle,
                      outpath, outfile, save=True):
    """
    Creates a comparison of crossections of two experiments.
    INPUT:
        dset: Dictionary containing xarrays of two experiments and one delta.
        var: Tuple of variables to plot. First element: Contourf variable
                                         Second element: Contour variable
        plt_settings: Dictionary containing all relevant plot settings.
        coords: Tuple of coordinates to use as axes. First element: X-axis
                                                     Second element: Y-axis
    """
    fig, axes = init_subfig(style=None, asprat=(8, 13), spine=True, offset_x=0,
                            offset_y=0, nrow=3, ncol=1, sharey=False,
                            sharex=True)
    pl = {}
    j = 0
    for exp in list(dset.keys())[:2]:
        # -- filled contour plot
        axes[j, 0], pl[j] = hf_contourf(axes[j, 0],
                                        dset[exp][coords[0]],
                                        dset[exp][coords[1]],
                                        dset[exp][var[0]],
                                        levels=level[0], cmap=cmap,
                                        extend='both')
        fig.colorbar(pl[j], ax=axes[j, 0], orientation='vertical', label=clabel)

        # -- overlayed contour plot
        if var[1]:
            axes[j, 0], pl1 = hf_contour(axes[j, 0],
                                         dset[exp][coords[0]],
                                         dset[exp][coords[1]],
                                         dset[exp][var[1]],
                                         levels=level[1], linelev=[0],
                                         clabel=True)

        axes[j, 0].set_title(hfatt.exp_att[exp].label)
        j += 1

    # -- delta plot
    axes[2, 0], pl[2] = hf_contourf(axes[2, 0],
                                    dset['delta'][coords[0]],
                                    dset['delta'][coords[1]],
                                    dset['delta'][var[0]],
                                    linelev=None, levels=del_level[0],
                                    cmap=del_cmap, extend='both')
    fig.colorbar(pl[2], ax=axes[2, 0], orientation='vertical', label=clabel)

    axes[2, 0].set_title(f'{hfatt.exp_att[list(dset.keys())[0]].label} - ' +
                         f'{hfatt.exp_att[list(dset.keys())[1]].label}')

    # -- make plot nice
    if coords[0] == 'time':
        fig.autofmt_xdate()
        axes[2, 0].xaxis.set_major_formatter(mdates.DateFormatter('%d. %b'))
    axes = set_label(axes, xlabel, ylabel)
    axes = set_limit(axes, xlimit, ylimit)
    fig = set_title(fig, suptitle, pad=0.5, rect=[0, 0, 1, 0.95])

    save_plot(outpath, outfile) if save else plt.show()


def plt_comp_contourf_map(dset, var, clabel, cmap, del_cmap, level, del_level,
                          suptitle, projection, outpath, outfile, save=True):
    """
    Creates a comparison of crossections of two experiments.
    INPUT:
        dset: Dictionary containing xarrays of two experiments and one delta.
        var: Variable to plot.
        plt_settings: Dictionary containing all relevant plot settings.
    """
    fig, axes = init_subfig(style=None, asprat=(8, 13), spine=False, offset_x=0,
                            offset_y=0, nrow=3, ncol=1, sharey=False,
                            sharex=True, proj=projection)
    pl = {}
    j = 0
    for exp in list(dset.keys())[:2]:
        # -- filled contour plot
        axes[j, 0], pl[j] = hf_contourf(axes[j, 0],
                                        dset[exp]['lon'],
                                        dset[exp]['lat'],
                                        dset[exp][var],
                                        transform=ccrs.PlateCarree(),
                                        levels=level, cmap=cmap, extend='both')
        fig.colorbar(pl[j], ax=axes[j, 0], orientation='vertical', label=clabel)

        if var in ['pr', 'prw', 'rh2', 'clivi', 'cllvi', 'clwvi']:
            cmap = pl[j].get_cmap()
            cmap.set_under('w')
            pl[j].set_cmap(cmap)

        axes[j, 0].set_title(hfatt.exp_att[exp].label)
        axes[j, 0].coastlines()
        if var == 'sst' or var == 'sic':
            axes[j, 0].add_feature(cart.feature.LAND, zorder=100, edgecolor='k')
        j += 1

    # -- delta plot
    axes[2, 0], pl[2] = hf_contourf(axes[2, 0],
                                    dset['delta']['lon'],
                                    dset['delta']['lat'],
                                    dset['delta'][var],
                                    transform=ccrs.PlateCarree(),
                                    levels=del_level, cmap=del_cmap,
                                    extend='both')
    fig.colorbar(pl[2], ax=axes[2, 0], orientation='vertical', label=clabel)

    axes[2, 0].set_title(f'{hfatt.exp_att[list(dset.keys())[0]].label} - ' +
                         f'{hfatt.exp_att[list(dset.keys())[1]].label}')
    axes[2, 0].coastlines()
    if var == 'sst' or var == 'sic':
        axes[2, 0].add_feature(cart.feature.LAND, zorder=100, edgecolor='k')

    # -- make plot nice
    fig = set_title(fig, suptitle, pad=0.5, rect=[0, 0, 1, 0.95])

    save_plot(outpath, outfile) if save else plt.show()


def plt_comp_profiles(dset, var, xlabel, ylabel, xlimit, ylimit, suptitle,
                      outpath, outfile, save=True):
    """Creates a profile plot of a given variable for multiple experiments"""
    fig, axis = init_fig(style=None, asprat=(4, 6), spine=False, offset_x=0,
                         offset_y=0)

    for exp in list(dset.keys()):
        axis[0, 0].plot(dset[exp][var], dset[exp]['height'],
                        label=hfatt.exp_att[exp].label,
                        color=hfatt.exp_att[exp].color,
                        ls=hfatt.exp_att[exp].ls,
                        lw=hfatt.exp_att[exp].lw)

    plt.legend(frameon=False, fontsize=7)
    axis = plt_vline(axis, x=0.0, ls=':', color='black', lw=0.8)
    axis = set_label(axis, xlabel, ylabel)
    axis = set_limit(axis, xlimit, ylimit)
    axis[0, 0].set_title(suptitle, pad=20.)
    #plt.xticks([-40., -20., 0., 20.])

    save_plot(outpath, outfile) if save else plt.show()


def plt_comp_lineplot(dset, var, xlabel, ylabel, xlimit, ylimit, suptitle,
                      outpath, outfile, save=True):
    """Creates a line plot of a given variable for multiple experiments"""
    fig, axis = init_fig(style=None, asprat=(6, 3.75), spine=False, offset_x=10,
                         offset_y=10)

    for exp in list(dset.keys()):
        axis[0, 0].plot(dset[exp][var[0]], dset[exp][var[1]],
                        label=hfatt.exp_att[exp].label,
                        color=hfatt.exp_att[exp].color,
                        ls=hfatt.exp_att[exp].ls,
                        lw=hfatt.exp_att[exp].lw)

    #plt.legend(frameon=False, loc='center left', bbox_to_anchor=(1.05, 0.5))
    #ncol=2 if len(dset.keys()) > 6 else 1
    ncol=1
    plt.legend(frameon=False, ncol=ncol)
    if var[0] == 'time':
        fig.autofmt_xdate()
        axis[0, 0].xaxis.set_major_formatter(mdates.DateFormatter('%d. %b'))
        axis = plt_hline(axis, y=0.0, ls=':', color='black', lw=0.8)
    elif var[0] == 'lat':
        axis = plt_vline(axis, x=0.0, ls=':', color='black', lw=0.8)
    axis = set_label(axis, xlabel, ylabel)
    axis = set_limit(axis, xlimit, ylimit)
    fig = set_title(fig, suptitle, pad=0.5, rect=[0, 0, 1, 0.95])

    save_plot(outpath, outfile) if save else plt.show()
    
    
def plt_comp_lineplot_multiple(dset, varlst, xlabel, ylabel, xlimit, ylimit,
                               xticks, yticks, suptitle, outpath, outfile,
                               true_time=True, save=True):
    """Creates a line plot of up to four variables for multiple experiments"""
    fig, axis = init_fig(style=None, asprat=(8.5, 3.75), spine=False, offset_x=10,
                         offset_y=10)
    
    ls = ['-', '--', '-.', ':']
    for exp in list(dset.keys()):
        for i, var in enumerate(varlst[1]):
            label=hfatt.exp_att[exp].label if i == 0 else None
            axis[0, 0].plot(dset[exp][varlst[0]], dset[exp][var],
                            label=label,
                            color=hfatt.exp_att[exp].color,
                            ls=ls[i],
                            lw=hfatt.exp_att[exp].lw*1.1)

    lines = axis[0, 0].get_lines()
    legend1 = plt.legend(frameon=False, loc='lower left')
    legend2 = plt.legend([lines[i] for i in [0, 1, 2, 3]],
                         [hfatt.tem_var[var].lname for var in varlst[1]],
                         frameon=False, loc='center left', bbox_to_anchor=
                         (1.05, 0.5))
    axis[0, 0].add_artist(legend1)
    axis[0, 0].add_artist(legend2)
    
    if varlst[0] == 'time':
        if true_time:
            fig.autofmt_xdate()
            axis[0, 0].xaxis.set_major_formatter(mdates.DateFormatter('%d. %b'))
        else:
            axis[0, 0].set_xticks(xticks)
            axis[0, 0].set_xticklabels(['0', '2', '4', '6', '8', '10'])
        axis = plt_hline(axis, y=0.0, ls=':', color='black', lw=0.8)
    elif varlst[0] == 'lat':
        axis = plt_vline(axis, x=0.0, ls=':', color='black', lw=0.8)
    
    axis = set_label(axis, xlabel, ylabel)
    axis = set_limit(axis, xlimit, ylimit)
    axis = set_ticks(axis, None, yticks)
    fig = set_title(fig, suptitle, pad=0.5, rect=[0, 0, 1, 0.9])
    plt.tight_layout()

    save_plot(outpath, outfile) if save else plt.show()    


def plt_comp_lineplot_log(dset, var, xlabel, ylabel, xlimit, ylimit, suptitle,
                          outpath, outfile, save=True):
    """Creates a line plot of a given variable for multiple experiments with
    logarithmic y axis."""
    fig, axis = init_fig(style=None, asprat=(6, 4.5), spine=False, offset_x=10,
                         offset_y=10)

    for exp in list(dset.keys()):
        axis[0, 0].plot(dset[exp][var[0]], dset[exp][var[1]],
                        label=hfatt.exp_att[exp].label,
                        color=hfatt.exp_att[exp].color,
                        ls=hfatt.exp_att[exp].ls,
                        lw=hfatt.exp_att[exp].lw)
    
    ncol=2 if len(dset.keys()) > 6 else 1
    plt.legend(frameon=False, ncol=ncol)
    if var[0] == 'time':
        fig.autofmt_xdate()
        axis[0, 0].xaxis.set_major_formatter(mdates.DateFormatter('%d. %b'))
    elif var[0] == 'lat':
        axis = plt_vline(axis, x=0.0, ls=':', color='black', lw=0.8)
    axis[0, 0].set_yscale('log')
    axis = set_label(axis, xlabel, ylabel)
    axis = set_limit(axis, xlimit, ylimit)
    fig = set_title(fig, suptitle, pad=0.5, rect=[0, 0, 1, 0.95])

    save_plot(outpath, outfile) if save else plt.show()


def plt_qbo_temporal_profiles(dset, var, xlabel, ylabel, xlimit_f, xlimit_Δ,
                              ylimit, suptitle, outpath, outfile, save=True):
    """Creates a comparison of the temporal evolution of QBO zonal wind profiles
    for two experiments."""
    fig, axis = init_subfig(style=None, asprat=(12, 6), spine=False, offset_x=0,
                            offset_y=0, nrow=1, ncol=3, sharey=True, 
                            sharex=False)
    pl = {}
    j = 0

    # -- experiment plots
    for exp in list(dset.keys())[:2]:
        sns.set_palette('rocket', n_colors=dset[exp].sizes['time'])
        col = 0
        for day in dset[exp]['time']:
            axis[0, j].plot(dset[exp][var].sel({'time': day}), dset[exp]['height'],
                            color=f'C{col}')
            col += 1
        axis[0, j].set_title(hfatt.exp_att[exp].label)
        j += 1

    # -- delta plots
    col = 0
    for day in dset[exp]['time']:
        axis[0, 2].plot(dset['delta'][var].sel({'time': day}), dset['delta']['height'],
                        color=f'C{col}')
        axis[0, 2].set_title(f'{hfatt.exp_att[list(dset.keys())[0]].label} - ' +
                             f'{hfatt.exp_att[list(dset.keys())[1]].label}')
        col += 1

    axis = plt_vline(axis, x=0.0, ls=':', color='black', lw=0.8)
    axis = set_label(axis, xlabel, ylabel)
    axis = set_limit(axis, xlimit_f, ylimit)
    axis[0, 2].set_xlim(xlimit_Δ)
    fig = set_title(fig, suptitle, pad=0.5, rect=[0, 0, 1, 0.95])

    save_plot(outpath, outfile) if save else plt.show()


def plt_comp_QBOforc(dset, varlst, color, ls, lw, xlimit, ylimit,
                     suptitle, outpath, outfile, save=True):
    fig, axis = init_subfig(style=None, asprat=(7, 6), spine=False,
                            offset_x=0, offset_y=0, nrow=1, ncol=2,
                            sharey=True, sharex=False)

    j = 0
    for exp in list(dset.keys()):
        if 'ub' in dset[exp].keys():
            dset[exp]['ub'] = dset[exp]['ub'] * 0.05

        for var in varlst:
            axis[0, j].plot(dset[exp][var],
                            dset[exp]['height'],
                            color=color[exp][var],
                            ls=ls[var],
                            lw=lw[var],
                            label=var)
        axis[0, j].set_title(hfatt.experiment[exp].label, pad=10.)
        axis[0, j].legend(frameon=False)
        j += 1

    axis = plt_vline(axis, x=0.0, ls=':', color='black', lw=0.8)
    axis = set_label(axis, 'du/dt ($\mathrm{m\,s^{-1}\,day^{-1}}$)',
                     'Height (km)')
    axis = set_limit(axis, xlimit, ylimit)
    fig = set_title(fig, suptitle, pad=0.5, rect=[0, 0, 1, 0.9])

    save_plot(outpath, outfile) if save else plt.show()