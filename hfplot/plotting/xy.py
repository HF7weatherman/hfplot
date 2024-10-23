# -- import packages
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import hfplot.figure.figure as hffig

def plot_comp_plot(
        dset: dict, vars: tuple, labels: tuple, limits: tuple, suptitle: str,
        log: tuple=(None, None), type: str='line', **kwargs
        ):
    """Creates a line plot of a given variable for multiple experiments"""
    
    fig, axis = hffig.init_fig(**kwargs)
    for key in list(dset.keys()):
        if type=='line':
            axis[0, 0].plot(
                dset[key][vars[0]], dset[key][vars[1]], label=key,
                )
        elif type=='scatter':
            axis[0, 0].scatter(
                dset[key][vars[0]], dset[key][vars[1]], label=key,
                )
        else:
            raise ValueError(
                "No valid plot type specified! Valid plot types are:" +
                "'line' or 'scatter'."
                )
            
    if vars[0] == 'time':
        fig.autofmt_xdate()
        axis[0, 0].xaxis.set_major_formatter(mdates.DateFormatter('%d. %b'))
    elif vars[0] == 'lat':
        axis = hffig.plt_vline(axis)

    if log[0]: axis[0, 0].set_xscale('log')
    if log[1]: axis[0, 0].set_yscale('log')

    axis = hffig.plt_hline(axis)
    axis = hffig.set_label(axis, labels[0], labels[1])
    axis = hffig.set_limit(axis, limits[0], limits[1])

    plt.legend(frameon=False)
    plt.title(suptitle)
    return fig, axis