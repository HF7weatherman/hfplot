import hfplot
from importlib import resources as impresources

class style:
    def __init__(self, mplstyle=None, basewidth=None):
        self.mplstyle = mplstyle
        self.basewidth = basewidth
 
STYLES = {
    'paper_small': style(
        impresources.files(hfplot)/"settings/paper.mplstyle", 3.27
        ),
    'paper_medium': style(
        impresources.files(hfplot)/"settings/paper.mplstyle", 4.00
        ),
    'paper_large': style(
        impresources.files(hfplot)/"settings/paper.mplstyle", 4.72
        ),
    'poster': style(
        impresources.files(hfplot)/"settings/poster.mplstyle", 7.00
        ),
    'stamp': style(
        impresources.files(hfplot)/"settings/paper.mplstyle", 1.9685
        ),
    }