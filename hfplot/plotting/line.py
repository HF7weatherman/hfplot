# -- Import packages
from pathlib import Path
import matplotlib as mpl
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

from hfplt.settings import


# ==============================================================================
#                     P L O T T I N G   S T Y L E S
# ==============================================================================
mplstyle = {'paper_column': prj_dir/Path('lib/paper.mplstyle'),
            'paper_interm': prj_dir/Path('lib/paper.mplstyle'),
            'paper_full': prj_dir/Path('lib/paper.mplstyle'),
            'thesis': prj_dir/Path('lib/paper.mplstyle'),
            'poster': prj_dir/Path('lib/poster.mplstyle'),
            'talk': prj_dir/Path('lib/talk.mplstyle'),
            'talk_column': prj_dir/Path('lib/talk.mplstyle'),
            'talk_full': prj_dir/Path('lib/talk.mplstyle'),
            'stamp': prj_dir/Path('lib/paper.mplstyle')}

basewidth = {'paper_column': 3.27,
             'paper_interm': 4.,
             'paper_full': 4.72,
             'thesis': 5.55,
             'poster': 7.00,
             'talk': 5.98,
             'talk_column': 3.27,
             'talk_full': 4.72,
             'stamp': 1.9685}


# -- Functions to create and save figures
def init_fig(
        style=None, asprat=(4, 3), spine=False, offset_x=0, offset_y=0,
        proj=None
        ):
    """Initializes a single figure."""
    if style:
        figsize = (basewidth[style], basewidth[style] * (asprat[1]/asprat[0]))
        plt.style.use(str(mplstyle[style]))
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


def init_subfig(style=None, asprat=(4, 3), spine=False, offset_x=0,
                offset_y=0, nrow=1, ncol=2, sharey=False, sharex=False,
                proj=None, **kwargs):
    """Initializes a figure with multiple subplots."""
    if style:
        plt.style.use(mplstyle[style])
        figsize = (basewidth[style], basewidth[style] * (asprat[1]/asprat[0]))
    else:
        mpl.rcParams.update(mpl.rcParamsDefault)
        figsize=(asprat[0], asprat[1])

    fig, axes = plt.subplots(
        nrows=nrow, ncols=ncol, sharey=sharey, sharex=sharex, figsize=figsize,
        squeeze=False, subplot_kw={'projection': proj}, **kwargs
        )
    axes = set_spines(axes, offset_x, offset_y, spine)
    return fig, axes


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


def plt_vline(axis, **kwargs):
    """Plots vertical lines into all subplots."""
    for i in range(0, axis.ravel().shape[0]):
        axis.ravel()[i].axvline(**kwargs)
    return axis

def plt_hline(axis, **kwargs):
    """Plots horizontal lines into all subplots."""
    for i in range(0, axis.ravel().shape[0]):
        axis.ravel()[i].axhline(**kwargs)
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


def set_title(fig, suptitle, **kwargs):
    """Sets the title of a figure and aranges the axes nicely."""
    plt.tight_layout(**kwargs)
    fig.suptitle(suptitle, weight='bold')
    return fig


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


def save_plot(outpath, outfile):
    """Saves the current figure to 'outpath/outfile'"""
    if not outpath.exists():
        outpath.mkdir(parents=True)
    plt.savefig(str(outpath/outfile), dpi=600, facecolor='w',
                edgecolor='w', orientation='portrait', format=None,
                transparent=False, metadata=None)
    plt.show()