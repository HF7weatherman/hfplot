class style:
    def __init__(self, mplstyle=None, basewidth=None):
        self.mplstyle = mplstyle
        self.basewidth = basewidth
 
STYLES = {
    'paper_small': style('paper.mplstyle', 3.27),
    'paper_medium': style('paper.mplstyle', 4.00),
    'paper_large': style('paper.mplstyle', 4.72),
    'poster': style('poster.mplstyle', 7.00),
    'stamp': style('paper.mplstyle', 1.9685),
    }