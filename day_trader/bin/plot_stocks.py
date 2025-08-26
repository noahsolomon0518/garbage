import yfinance as yf
import matplotlib.pyplot as plt
import argparse


def run_plot_stocks(stocks, date, column = "Close", num_days = 1):
    for stock in stocks:
        next_date = date[:-2] + str(int(date[-2:])+num_days)
        df = yf.download(stock, date, next_date, progress=False, interval="1m", period="1m")
        plt.plot(df[column])

    plt.show()




if __name__ == "__main__":

    parser = argparse.ArgumentParser()
    parser.add_argument("date", type = str)
    parser.add_argument("stocks", nargs="+", type=str)
    parser.add_argument("--column", required=False, type = str, default = "Close")
    parser.add_argument("--num_days", required=False, type = int, default = 1)

    
    args = parser.parse_args()
    
    
    run_plot_stocks(args.stocks, args.date, args.column, args.num_days)

