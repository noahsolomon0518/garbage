import yfinance as yf
import numpy as np


def get_stock_data(stock, date):
    next_date = date[:-2] + str(int(date[-2:])+1)
    return yf.download(stock, date, next_date, progress = False, interval="1m")


def get_max_point(points, return_index = False):
    """ Returns the max point of a provided list of `Point` objects"""
    ys = [p.y for p in points]
    if return_index:
        return np.argmax(ys)
    return points[np.argmax(ys)]

def get_min_point(points, return_index = False):
    """ Returns the min point of a provided list of `Point` objects"""
    ys = [p.y for p in points]
    if return_index:
        return np.argmin(ys)
    return points[np.argmin(ys)]

