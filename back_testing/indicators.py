from talib import OBV, LINEARREG_SLOPE, LINEARREG_ANGLE
import math
import numpy as np
from sklearn.preprocessing import normalize
from sklearn.linear_model import LinearRegression
from scipy.signal import argrelextrema

def OBV_SLOPE(close, volume, time_period):
    return LINEARREG_SLOPE(OBV(close, volume), time_period)

def OBV_ANGLE(close, volume, time_period):
    m = OBV_SLOPE(close, volume, time_period)
    print(m)
    
    return np.arctan(m) * (180/math.pi)

def NORMALIZE(close):
    return normalize(close)


def NORMALIZED_LINREG_ANGLE(close, time_period):
    x = np.array([i for i in range(len(close))]).reshape(-1,1)
    model = LinearRegression().fit(x, close)
    predictions = model.predict(x)
    residuals = np.array(close - predictions)
    normed_residuals = (residuals - np.mean(residuals))/np.std(residuals)
    return LINEARREG_ANGLE(normed_residuals, time_period)

def NORMALIZED_OBV_ANGLE(close, volume, time_period):
    return NORMALIZED_LINREG_ANGLE(OBV(close, volume), time_period)


def LOWS_AND_HIGHS(close, order = 5):
    close = np.array(close)
    max_ids = argrelextrema(close, np.greater, order=order)[0]
    min_ids = argrelextrema(close, np.less, order=order)[0]
    lows_and_highs = np.zeros((len(close)))
    lows_and_highs[max_ids] = 1
    lows_and_highs[min_ids] = -1
    return lows_and_highs



def BREAKOUT(close):
    lows_and_highs = LOWS_AND_HIGHS()


    
