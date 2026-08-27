import MetaTrader5 as mt5
import pandas as pd

# 1. MT5 ke sath connection shuru karein
if not mt5.initialize():
    print("initialize() failed, error code =", mt5.last_error())
    quit()

# 2. Settings define karein (Currency pair aur timeframe)
symbol = "EURUSD"
timeframe = mt5.TIMEFRAME_H1  # 1-Hour timeframe
num_candles = 50             # Pichli 50 candles

# 3. Historical data fetch karein
rates = mt5.copy_rates_from_pos(symbol, timeframe, 0, num_candles)

# 4. Connection close kar dein
mt5.shutdown()

# 5. Data ko Pandas DataFrame mein convert karke print karein
if rates is not None:
    # Data ko table ki shakal mein dhalna
    df = pd.DataFrame(rates)
    
    # Time ko readable date format mein convert karna
    df['time'] = pd.to_datetime(df['time'], unit='s')
    
    print(f"--- {symbol} ke pichle {num_candles} Candles ka Data (1H) ---")
    # Hum sirf zaroori columns print karenge: Time, Open, High, Low, Close, Volume
    print(df[['time', 'open', 'high', 'low', 'close', 'tick_volume']])
else:
    print("Data fetch karne mein masla hua, rates mil nahi rahe.")