from talib import MA
import yfinance as yf
from backtesting import Backtest
import argparse
from strategy import *
import pandas as pd
import os
from tqdm import tqdm
from datetime import date, timedelta

end = date.today()
start =  end -  timedelta(days=7)
start = start.strftime("%Y-%m-%d")
end = end.strftime("%Y-%m-%d")

def download(stock_name, data: str = "minutes"):
    if data == "minutes":
        data =  yf.download(stock_name, start = start, end = end, progress = False, interval="1m", show_errors=False)
        data["stock_name"] = [stock_name for i in range(len(data.index))]
        return data
    if data == "days":
        data =  yf.download(stock_name, period = "max", progress = False, interval="1d", show_errors=False)
        data["stock_name"] = [stock_name for i in range(len(data.index))]
        return data
    # 2008 recession where market is bearish
    if data == "2008_days":
        data =  yf.download(stock_name, start = "2007-12-01", end = "2009-01-01", progress = False, interval="1d", show_errors=False)
        data["stock_name"] = [stock_name for i in range(len(data.index))]
        return data


def load_smp_500(num_symbols = 500, overwrite = False, data = "minutes"):
    save_name = f"stock_data/stock_data_smp_{str(num_symbols)}_{data}"

    if os.path.exists(save_name) and not overwrite:
        df = pd.read_csv(save_name)
        df.index = pd.to_datetime(df["Datetime"])
    else:
        stock_names = list(pd.read_csv("symbol_names.csv")["Symbol"])[:num_symbols]
        df = pd.concat([download(name, data) for name in tqdm(stock_names)])
        df.to_csv(save_name, index_label = "Datetime")
    dfs = [group for _, group in df.groupby("stock_name")]
    return dfs






if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("strategy", type = str, help = "Name of strategy as appears in strategy.py file.")
    parser.add_argument("--cash", type = int, default = 10000, help = "Amount of initiale money to invest.")
    parser.add_argument("--commission", type = float, default = 0.002, help = "Commission per trade.")
    parser.add_argument("--overwrite", action = "store_true", default = False)
    parser.add_argument("--num_symbols", type = int, default = 100, help = "Total number of symbols to use in backtest.")
    parser.add_argument("--data", type = str, choices = ["minutes", "days", "2008_days"])
    parser.add_argument("--optimize", action = "store_true")

    args = parser.parse_args()

    module = __import__("strategy")
    class_ = getattr(module, args.strategy)


    dfs = load_smp_500(args.num_symbols, args.overwrite, args.data)

    stat_series = []

    for df in tqdm(dfs):
        bt = Backtest(df, class_, cash = 10000, commission = args.commission)
        name = df["stock_name"][0]
        results_dir = f"results/{args.strategy}"
        if not os.path.exists(results_dir): os.mkdir(results_dir)
        if args.optimize:
            stats = bt.optimize(**class_.OPTIMIZE_PARAMS)
        else:
            stats = bt.run()

        try:
            bt.plot(filename = results_dir + "/" + name, open_browser=False)
        except:
            pass
        stat_series.append(stats)
    

    stat_df = pd.concat(stat_series, axis = 1).T
    mean_return = str(stat_df["Return [%]"].mean())
    mean_sharpe = str(stat_df["Sharpe Ratio"].mean())
    mean_win    = str(stat_df["Win Rate [%]"].mean())
    stat_df.to_csv("results/" + args.strategy + "/results.csv")
    print(f"Mean return  ----> {mean_return}%")
    print(f"Sharpe Ratio ----> {mean_sharpe}")
    print(f"Mean Win     ----> {mean_win}%")
    print("Number of trades =", stat_df["# Trades"].sum())
    print("Avg buy and hold =", stat_df["Buy & Hold Return [%]"].mean())
