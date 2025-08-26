from scipy.signal import argrelextrema
import matplotlib.pyplot as plt
from trader.detectors.stock_types import Low, High
import numpy as np
import yfinance as yf

""" Gets the indices of lows and highs of a stock by a window size of `order` """
def detect_lows_and_highs(stock_prices, order = 5, combine = False):
    stock_prices = np.array(stock_prices)
    max_ids = argrelextrema(stock_prices, np.greater, order=order)[0]
    min_ids = argrelextrema(stock_prices, np.less, order=order)[0]
    # Create `Low` and `High` objects.
    lows = [Low(id, stock_prices[id]) for id in list(min_ids)]
    highs = [High(id, stock_prices[id]) for id in list(max_ids)]
    if combine:
        return combine_lows_and_highs(lows, highs)
    return lows, highs
    
""" Combine lows list and highs list into one list that respects time. """
def combine_lows_and_highs(lows, highs, copy = True):
    # Combine them.
    if copy:
        lows = lows.copy()
        highs = highs.copy()

    low_and_high_history = []
    while lows or highs:
        if lows and not highs:
            low_and_high_history.append(lows.pop(0))
        elif highs and not lows:
            low_and_high_history.append(highs.pop(0))
        else:
            min_or_max = lows.pop(0) if lows[0].x < highs[0].x else highs.pop(0)
            low_and_high_history.append(min_or_max)
    return low_and_high_history


""" Plots out the lows and highs of a provided `stock` """
def plot_lows_and_highs(stock, date, order = 4):
    next_date = date[:-2] + str(int(date[-2:])+1)
    data = yf.download(stock, date, next_date, progress=False, interval="1m")
    lows, highs = detect_lows_and_highs(np.array(data["Close"]), order)
    min_idx = [low.x for low in lows]
    max_idx = [high.x for high in highs]
    plt.figure(figsize=(15, 8))
    plt.plot(data['Close'], zorder=0)
    plt.scatter(data.iloc[max_idx].index, data.iloc[max_idx]['Close'],
    label='Maxima', s=100, color="green", marker='^')
    plt.scatter(data.iloc[min_idx].index, data.iloc[min_idx]['Close'],
    label='Minima', s=100, color="red", marker='v')
    plt.legend()
    plt.show()


if __name__ == "__main__":
    plot_lows_and_highs("AAPL", "2022-11-21", order = 5)