from trader.detectors.stock_types import Wave, Low, High
from trader.detectors.low_high_detector import detect_lows_and_highs
from trader.detectors.utils import get_stock_data

def detect_waves(stock_prices):
    lows_and_highs = detect_lows_and_highs(stock_prices, combine = True)

    
    waves = []
    for wave_start in range(0, len(lows_and_highs)-3):
        left, center, right = lows_and_highs[wave_start:wave_start+3]
        print(left, center,right)
        found_wave = False
        if(type(left) == Low and type(center) == High and type(right) == Low):
            found_wave = True
        elif(type(left) == High and type(center) == Low and type(right) == High):
            found_wave = True

        if found_wave: 
            waves.append(Wave(
                left,
                center,
                right
            ))





if __name__ == "__main__":
    df = get_stock_data("AAPL", "2022-11-23")
    detect_waves(df["Close"])


