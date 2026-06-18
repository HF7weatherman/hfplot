import hfplot
from importlib import resources as impresources

class style:
    def __init__(self, mplstyle=None, basewidth=None):
        self.mplstyle = mplstyle
        self.basewidth = basewidth
 
STYLES = {
    'agu': {
        'paper_small': style(
            impresources.files(hfplot)/"settings/paper.mplstyle", 3.27
            ),
        'paper_medium': style(
            impresources.files(hfplot)/"settings/paper.mplstyle", 4.00
            ),
        'paper_large': style(
            impresources.files(hfplot)/"settings/paper.mplstyle", 4.72
            ),
        'stamp': style(
            impresources.files(hfplot)/"settings/paper.mplstyle", 1.9685
            ),
        },
    'ams': {
        'one_column': style(
            impresources.files(hfplot)/"settings/paper.mplstyle", 3.2
            ),
        'twothird_page': style(
            impresources.files(hfplot)/"settings/paper.mplstyle", 4.5
            ),
        'two_column': style(
            impresources.files(hfplot)/"settings/paper.mplstyle", 5.5
            ),
        'two_column_plus': style(
            impresources.files(hfplot)/"settings/paper.mplstyle", 6.5
            ),
        },
    }
