from trader.detectors.breakout_detector import detect_breakouts_from_series
from bin.plot_breakouts import plot_breakout
import yfinance as yf
import pandas as pd
from datetime import date, timedelta

end = date.today()
start =  end -  timedelta(days=7)

start = start.strftime("%Y-%m-%d")
end = end.strftime("%Y-%m-%d")

print(start, end)
stock_names = pd.read_csv("bats_symbols.csv")["Name"]
for name in stock_names:
    increase_breakouts = []
    decrease_breakouts = []
    df = yf.download(name, start, end, progress = False, interval="1m")
    dec, inc = detect_breakouts_from_series(df["Close"], max_fails=4, order = 5, pct_change=0.01)
    increase_breakouts.extend(inc)
    decrease_breakouts.extend(dec)
    plot_breakout(list(df["Close"]), increase_breakouts + decrease_breakouts)




