# -- imoport packages
import matplotlib.pyplot as plt
import matplotlib.dates  as mdates
import cartopy.crs as ccrs
import matplotlib as mpl
import xarray as xr
import hfplot.figure.figure as hffig


# ==============================================================================
#                        HIGH LEVEL PLOTTING FUNCTIONS
# ==============================================================================
def plot_contourf(
        dset: xr.DataArray, coords: tuple, vars: tuple, levels: tuple,
        cmap: str, limits: tuple, labels: tuple, clabel: str, suptitle: str,
        map: bool=False, **kwargs
        ):
    """ Creates a crossection of one experiment"""
    if map:
        projection = ccrs.Mollweide()
        transform = ccrs.PlateCarree()
    else:
        projection = None
        transform = None
    
    fig, axis = hffig.init_fig(proj=projection, **kwargs)
    axis[0, 0], pl = hf_contourf(
        axis[0, 0], dset[coords[0]], dset[coords[1]], dset[vars[0]],
        levels=levels[0], cmap=cmap, extend='both', transform=transform,
        )
    fig.colorbar(pl, ax=axis[0, 0], orientation='vertical', label=clabel)

    if vars[1]:
        axis[0, 0], pl1 = hf_contour(
            axis[0, 0], dset[coords[0]], dset[coords[1]], dset[vars[1]],
            levels=levels[1], highlight_level=[0], clabel=True,
            transform=transform,
            )
    
    if map: axis[0, 0].coastlines()
    axis[0, 0].set_title(suptitle)
    if coords[0] == 'time':
        fig.autofmt_xdate()
        axis[0, 0].xaxis.set_major_formatter(mdates.DateFormatter('%d. %b'))
    if not map:
        axis = hffig.set_label(axis, labels[0], labels[1])
        axis = hffig.set_limit(axis, limits[0], limits[1])
    
    return fig, axis
    
    
def plot_comp_contourf(
        dset: dict, coords: tuple, vars: tuple, levels: tuple, cmap: str,
        del_cmap: str, del_level: list, labels: tuple, clabel:str,
        limits: tuple, suptitle: str, map: bool=False, **kwargs,
        ):
    """Creates a comparison of crossections of two experiments."""
    if map:
        projection = ccrs.Mollweide()
        transform = ccrs.PlateCarree()
    else:
        projection = None
        transform = None
    
    fig, axes = hffig.init_subfig(
        asprat=(8, 13), nrow=3, ncol=1, sharex=True, proj=projection, **kwargs
        )
    for j, key in enumerate(list(dset.keys())[:2]):
        axes[j, 0], pl1 = hf_contourf(
            axes[j, 0], dset[key][coords[0]], dset[key][coords[1]],
            dset[key][vars[0]], levels=levels[0], cmap=cmap, extend='both',
            transform=transform,
            )
        fig.colorbar(pl1, ax=axes[j, 0], orientation='vertical', label=clabel)

        if vars[1]:
            axes[j, 0], pl2 = hf_contour(
                axes[j, 0], dset[key][coords[0]], dset[key][coords[1]],
                dset[key][vars[1]], levels=levels[1], highlight_level=[0],
                clabel=True, transform=transform,
                )
        axes[j, 0].set_title(key)

    axes[2, 0], pl1 = hf_contourf(
        axes[2, 0], dset['delta'][coords[0]], dset['delta'][coords[1]],
        dset['delta'][vars[0]], highlight_level=None, levels=del_level[0],
        cmap=del_cmap, extend='both', transform=transform,
        )
    axes[2, 0].set_title(f'{list(dset.keys())[0]} - {list(dset.keys())[1]}')
    fig.colorbar(pl1, ax=axes[2, 0], orientation='vertical', label=clabel)

    if coords[0] == 'time':
        fig.autofmt_xdate()
        axes[2, 0].xaxis.set_major_formatter(mdates.DateFormatter('%d. %b'))
    if not map:
        axes = hffig.set_label(axes, labels[0], labels[1])
        axes = hffig.set_limit(axes, limits[0], limits[1])
    fig = hffig.set_title(fig, suptitle, pad=0.5, rect=[0, 0, 1, 0.95])

    return fig, axes


# ==============================================================================
#                       MEDIUM LEVEL PLOTTING FUNCTIONS
# ==============================================================================
def hf_contourf(axis, X, Y, Z, highlight_level=None, **kwargs):
    """Creates a contourf plot with zero line."""
    if Z.shape[0] == X.shape[0]: Z = Z.transpose()
    pl = axis.contourf(X, Y, Z, **kwargs)
    if highlight_level:
        axis.contour(
            X, Y, Z, levels=highlight_level, colors='black', linewidths=0.5
            )
    return axis, pl


def hf_contour(
        axis, X, Y, Z, levels, color='black', highlight_level=None, ls=None,
        clabel=False, **kwargs
        ):
    """Creates a contour plot with thicker zero line."""
    lw = mpl.rcParams['lines.linewidth']
    if Z.shape[0] == X.shape[0]: Z = Z.transpose()
    pl0 = axis.contour(
        X, Y, Z, linewidths=lw, linestyles=ls, colors=color, levels=levels,
        **kwargs
        )
    if highlight_level:
        pl1 = axis.contour(
            X, Y, Z, linewidths=lw*1.5, linestyles=ls, colors=color,
            levels=highlight_level, **kwargs
            )
    if clabel:
        plt.clabel(pl0, inline=True, fmt='%1.0f')
        if highlight_level: plt.clabel(pl1, inline=True, fmt='%1.0f')

    return axis, pl0