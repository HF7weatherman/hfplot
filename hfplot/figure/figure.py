# -- Import packages
import matplotlib as mpl
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

from hfplot.settings import STYLES


# -- Functions to create and save figures
# ------------------------------------------------------------------------------
def init_fig(
        style=(None, None), asprat=(4, 3), spine=False, offset_x=0, offset_y=0,
        proj=None
        ):
    """Initializes a single figure."""
    if style:
        style = STYLES[style[0]][style[1]]
        figsize = (style.basewidth, style.basewidth * (asprat[1]/asprat[0]))
        plt.style.use(style.mplstyle)
    else:
        figsize = (asprat[0], asprat[1])
        mpl.rcParams.update(mpl.rcParamsDefault)

    fig, axis = plt.subplots(
            figsize=figsize,
            squeeze=False,
            subplot_kw={'projection': proj}
            )
    axis = set_spines(axis, offset_x, offset_y, spine)
    return fig, axis


def init_subfig(style=(None, None), asprat=(4, 3), spine=False, offset_x=0,
                offset_y=0, nrow=1, ncol=2, sharey=False, sharex=False,
                proj=None, **kwargs):
    """Initializes a figure with multiple subplots."""
    if style:
        style = STYLES[style[0]][style[1]]
        figsize = (style.basewidth, style.basewidth * (asprat[1]/asprat[0]))
        plt.style.use(style.mplstyle)
    else:
        mpl.rcParams.update(mpl.rcParamsDefault)
        figsize=(asprat[0], asprat[1])

    fig, axes = plt.subplots(
        nrows=nrow, ncols=ncol, sharey=sharey, sharex=sharex, figsize=figsize,
        squeeze=False, subplot_kw={'projection': proj}, **kwargs
        )
    axes = set_spines(axes, offset_x, offset_y, spine)
    axes = add_subfig_letters(axes)
    return fig, axes


def save_plot(outpath, outfile):
    """Saves the current figure to 'outpath/outfile'"""
    if not outpath.exists():
        outpath.mkdir(parents=True)
    plt.savefig(str(outpath/outfile), dpi=600, facecolor='w',
                edgecolor='w', orientation='portrait', format=None,
                transparent=False, metadata=None)
    plt.show()


# -- Functions to change general appearance of axes
# ------------------------------------------------------------------------------
def set_spines(axis, offset_x, offset_y, spine):
    """Sets the spine settings of initialized plot."""
    for i in range(0, axis.shape[0]):
        for j in range(0, axis.shape[1]):
            axis[i, j].spines['left'].set_position(('outward', offset_y))
            axis[i, j].spines['bottom'].set_position(('outward', offset_x))
            axis[i, j].spines['right'].set_position(('outward', offset_y))
            axis[i, j].spines['top'].set_position(('outward', offset_x))

            axis[i, j].spines['right'].set_visible(spine)
            axis[i, j].spines['top'].set_visible(spine)
    return axis


def log_p_axis(axis, yticks=None, formation=None):
    """Sets a logarithmic y-axis."""
    for i in range(0, axis.ravel().shape[0]):
        axis.ravel()[i].invert_yaxis()
        axis.ravel()[i].set_yscale('log')
        axis.ravel()[i].get_yaxis().set_major_formatter(ticker.ScalarFormatter())
        if yticks:
            axis.ravel()[i].set_yticks(yticks)
        if formation:
            ylabels = [format(label, formation) for label in
                       axis.ravel()[i].get_yticks()]
            axis.ravel()[i].set_yticklabels(ylabels)
    return axis


def add_2nd_xaxis(axis, tickpos, ticklabel, axislabel, log=False, loc='top'):
    """Adds a second x-axis to an axes object."""
    axis2 = axis.twiny()
    
    if log: axis2.set_xscale('log')
    if axislabel: axis2.set_xlabel(axislabel)
    axis2.set_xticks(tickpos['major'])
    
    if 'minor' in list(tickpos.keys()):
        axis2.set_xticks(tickpos['minor'], minor=True)
    axis2.get_xaxis().set_major_formatter(ticker.ScalarFormatter())
    axis2.get_xaxis().set_minor_formatter(ticker.NullFormatter())
    axis2.set_xticklabels(ticklabel['major'], minor=False)
    axis2.xaxis.set_ticks_position(loc)
    axis2.xaxis.set_label_position(loc)
    axis2.set_xlim(axis.get_xlim())
    
    if loc == 'bottom':
        opposite='top'
        axis2.spines[loc].set_position(('outward', 30))
    elif loc == 'top':
        opposite='bottom'
        offset = axis.spines[opposite].get_position()[1]
        axis2.spines[loc].set_position(('outward', offset))
    axis2.spines[opposite].set_visible(False)
    axis2.spines['right'].set_visible(False)
    axis2.spines['left' ].set_visible(False)
    
    return axis2


def add_2nd_yaxis(axis, tickpos, ticklabel, axislabel, log=False, loc='right'):
    """Adds a second y-axis to an axes object."""
    axis2 = axis.twinx()
    
    if log: axis2.set_yscale('log')
    if axislabel: axis2.set_ylabel(axislabel)
    axis2.set_yticks(tickpos['major'])
    
    if 'minor' in list(tickpos.keys()):
        axis2.set_yticks(tickpos['minor'], minor=True)
    axis2.get_yaxis().set_major_formatter(ticker.ScalarFormatter())
    axis2.get_yaxis().set_minor_formatter(ticker.NullFormatter())
    axis2.set_yticklabels(ticklabel['major'], minor=False)
    axis2.yaxis.set_ticks_position(loc)
    axis2.yaxis.set_label_position(loc)
    axis2.set_ylim(axis.get_ylim())
    
    if loc == 'left':
        opposite='right'
        axis2.spines[loc].set_position(('outward', 30))
    elif loc == 'right':
        opposite='left'
        offset = axis.spines[opposite].get_position()[1]
        axis2.spines[loc].set_position(('outward', offset))
    axis2.spines[opposite].set_visible(False)
    axis2.spines['top'].set_visible(False)
    axis2.spines['bottom' ].set_visible(False)
    
    return axis2


def adjust_subplot_width(axis, factor=1, **kwargs):
    pos1 = axis.get_position(**kwargs)
    pos2 = [pos1.x0, pos1.y0, pos1.width*0.8, pos1.height]
    axis.set_position(pos2)
    return axis


# -- Functions to make plots nice
# ------------------------------------------------------------------------------
def plt_vline(axis, x=0.0 , ls=':', color='black', lw=0.8, **kwargs):
    """Plots vertical lines into all subplots."""
    for i in range(0, axis.ravel().shape[0]):
        axis.ravel()[i].axvline(x=x, ls=ls, color=color, lw=lw, **kwargs)
    return axis


def plt_hline(axis, y=0.0, ls=':', color='black', lw=0.8, **kwargs):
    """Plots horizontal lines into all subplots."""
    for i in range(0, axis.ravel().shape[0]):
        axis.ravel()[i].axhline(y=y, ls=ls, color=color, lw=lw, **kwargs)
    return axis


def set_label(axis, xlabel, ylabel):
    """Sets the x- and y-label of a given axis."""
    for i in range(0, axis.shape[0]):
        axis[i, 0].set_ylabel(ylabel)
    for j in range(0, axis.shape[1]):
        axis[-1, j].set_xlabel(xlabel)
    return axis


def set_limit(axis, xlim, ylim):
    """Sets the x- and y-limits of a given axis."""
    if ylim:
        for i in range(0, axis.ravel().shape[0]):
            axis.ravel()[i].set_ylim(ylim)
    if xlim:
        for i in range(0, axis.ravel().shape[0]):
            axis.ravel()[i].set_xlim(xlim)
    return axis


def set_ticks(axis, xticks, yticks):
    """Sets the x- and y-ticks of a given axis."""
    if yticks:
        for i in range(0, axis.ravel().shape[0]):
            axis.ravel()[i].set_yticks(yticks)
    if xticks:
        for i in range(0, axis.ravel().shape[0]):
            axis.ravel()[i].set_xticks(xticks)
    return axis


def add_subfig_letters(axis, **kwargs):
    from string import ascii_lowercase
    alphabet = list(ascii_lowercase)

    kwargs.setdefault('fontweight', 'bold')
    kwargs.setdefault('ha', 'left')
    kwargs.setdefault('va', 'bottom')
        
    for ax, label in zip(axis.flat, alphabet):
        ax.text(0., 1.02, f"({label})", transform=ax.transAxes, **kwargs)
    return axis


def set_advanced_legend(fig, refaxis, elements=(None, None), **kwargs):
    if not (elements[0] and elements[1]):
        handles, labels = refaxis.get_legend_handles_labels()
    fig.legend(
        handles, labels, frameon=False, bbox_to_anchor=(0.5, 0),
        loc='upper center', **kwargs
        )
    

def set_advanced_colorbar(
        fig, axes, refplot, cbar_height_inch=0.2, pad=1.0, **kwargs
        ):
    figsize = fig.get_size_inches()
    cbar_height_fraction = cbar_height_inch/figsize[1]
    plt.tight_layout(pad=pad, rect=[0, cbar_height_fraction, 1, 1])
    
    # get x-coordinates of colorbar
    x0 = axes.ravel()[0].get_position().x0
    x1 = axes.ravel()[-1].get_position().x0 + \
         axes.ravel()[-1].get_position().width
    width = x1 - x0

    # get y-coordinates of colorbar
    y0 = 0.15*cbar_height_fraction
    height = 0.7*cbar_height_fraction

    # create colorbar
    ax = fig.add_axes([x0, y0, width, height])
    fig.colorbar(refplot, cax=ax, orientation='horizontal', **kwargs)
