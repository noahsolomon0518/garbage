import sys
import os 
import sys
import numpy as np
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from trader.detectors.breakout_detector import detect_breakouts_from_series
from trader.detectors.utils import get_stock_data
from trader.detectors.low_high_detector import detect_lows_and_highs
import matplotlib.pyplot as plt


def plot_breakout(data, breakouts):
    plt.clf()
    plt.plot(list(data), color = "gray")
    for breakout in breakouts:
        plt.plot([breakout.start.x, breakout.end.x], [breakout.start.y, breakout.end.y], color = "green")
    plt.show()






def run_plot_breakouts():
    df = get_stock_data('ITB', "2022-12-02")
    dec,inc = detect_breakouts_from_series(df["Close"], 0.01, max_fails=3)
    lows, highs = detect_lows_and_highs(np.array(df["Close"]), 5)
    min_idx = [low.x for low in lows]
    max_idx = [high.x for high in highs]
    plt.figure(figsize=(15, 8))
    plt.plot(list(df['Close']), zorder=0)
    plt.scatter(max_idx, df.iloc[max_idx]['Close'],
    label='Maxima', s=100, color="green", marker='^')
    plt.scatter(min_idx, df.iloc[min_idx]['Close'],
    label='Minima', s=100, color="red", marker='v')
    plt.legend()
    plt.plot(list(df["Close"]), color = "gray")
    for breakout in inc:
        plt.plot([breakout.start.x, breakout.end.x], [breakout.start.y, breakout.end.y], color = "green")
    for breakout in dec:
        plt.plot([breakout.start.x, breakout.end.x], [breakout.start.y, breakout.end.y], color = "red")
    plt.show()







if __name__ == "__main__":
    run_plot_breakouts()
