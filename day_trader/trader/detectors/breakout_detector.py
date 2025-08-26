""" Functions for breakout detections """
from trader.detectors.stock_types import LowOrHighClassification, Breakout, Low, High
from trader.detectors.low_high_detector import detect_lows_and_highs
from trader.detectors.utils import get_stock_data, get_max_point, get_min_point


def detect_breakouts_from_series(data, pct_change = 0.005, max_fails = 1, order = 5):
    """ Detects breakouts from raw stock data column. """
    lows_and_highs = detect_lows_and_highs(data, order, combine = True)
    return detect_breakouts_from_lows_and_highs(lows_and_highs, pct_change, max_fails)





""" Based on a collection of lows and highs determine the breakout points. """
def detect_breakouts_from_lows_and_highs(lows_and_highs, pct_change = 0.005, max_fails = 1):
    increase_breakouts = []
    decrease_breakouts = []
    i = 0 
    prev_i = -1
    while i < len(lows_and_highs) - 3:
        if(prev_i == i):
            i+=1
        prev_i = i
        if type(lows_and_highs[i]) == Low and type(lows_and_highs[i+1]) == High:
            breakout = detect_increase(lows_and_highs[i:], pct_change, max_fails)
            if type(breakout) == Breakout: 
                i += get_max_point(breakout.points, True)
                increase_breakouts.append(breakout)
            else:
                i += breakout
        elif type(lows_and_highs[i]) == High and type(lows_and_highs[i+1]) == Low:
            breakout = detect_decrease(lows_and_highs[i:], pct_change, max_fails)
            if type(breakout) == Breakout: 
                i += get_min_point(breakout.points, True)
                decrease_breakouts.append(breakout)
            else:
                i += breakout
        else:
            i+= 1
        


    return decrease_breakouts, increase_breakouts
        
        


""" Only higher lows/highs """
def detect_increase(lows_and_highs, pct_change = 0.01, max_fails = 1):
    previous_high = None
    previous_low = None
    fails = 0

    for i in range(len(lows_and_highs)):
        start = lows_and_highs[0]
        point = lows_and_highs[i]
        if type(point) == Low:
            # If there is a previous low compare and make sure this is a higher low
            if previous_low:
                if previous_low > point.y:
                    fails += 1
            previous_low = point.y
        else:
            assert type(point) == High
            if previous_high:
                if previous_high > point.y:
                    fails += 1
            previous_high = point.y

        if fails == max_fails:
            max_point_ind =  get_max_point(lows_and_highs[:i], return_index = True)
            max_point = lows_and_highs[max_point_ind]
            if (max_point.y - start.y)/start.y > pct_change:
                return Breakout(lows_and_highs[:max_point_ind+1])   
            else: 
                return max_point_ind
    return get_max_point(lows_and_highs, return_index = True)









""" Only higher lows/highs """
def detect_decrease(lows_and_highs, pct_change = 0.01, max_fails = 1):
    previous_high = None
    previous_low = None
    fails = 0

    for i in range(len(lows_and_highs)):
        start = lows_and_highs[0]
        point = lows_and_highs[i]
        if type(point) == Low:
            # If there is a previous low compare and make sure this is a lower low
            if previous_low:
                if previous_low < point.y:
                    fails += 1
            previous_low = point.y
        else:
            assert type(point) == High
            if previous_high:
                if previous_high < point.y:
                    fails += 1
            previous_high = point.y

        if fails == max_fails:
            min_point_ind =  get_min_point(lows_and_highs[:i], return_index = True)
            min_point = lows_and_highs[min_point_ind]
            if (min_point.y - start.y)/start.y < -pct_change:
                return Breakout(lows_and_highs[:min_point_ind+1])   
            else: 
                return min_point_ind
    return get_min_point(lows_and_highs, return_index = True)



if __name__ == "__main__":
    print("Getting stock")
    data = get_stock_data('AAPL', "2022-11-21")
    print("Calculating lows and highs")
    lows_and_highs = detect_lows_and_highs(data["Close"], combine=True)
    print("Detecting breakouts")
    dec, inc = detect_breakouts_from_lows_and_highs(lows_and_highs)
    print(dec, inc)