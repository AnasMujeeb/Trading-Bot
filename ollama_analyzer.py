import MetaTrader5 as mt5
import pandas as pd
import ollama

# 1. MT5 ke sath connection shuru karein
if not mt5.initialize():
    print("MT5 initialization failed, error code =", mt5.last_error())
    quit()

symbol = "EURUSD"

# Current Market Price hasil karein
tick = mt5.symbol_info_tick(symbol)
if tick is None:
    print("Failed to get tick data for", symbol)
    mt5.shutdown()
    quit()

current_bid = tick.bid
current_ask = tick.ask
current_price = (current_bid + current_ask) / 2  # Average market price

# 2. EURUSD ka pichli 20 candles ka data fetch karein
rates = mt5.copy_rates_from_pos(symbol, mt5.TIMEFRAME_H1, 0, 20)
mt5.shutdown()

# 3. Data ko DataFrame mein dhalna aur string banana
df = pd.DataFrame(rates)
df['time'] = pd.to_datetime(df['time'], unit='s')
data_summary = df[['time', 'open', 'high', 'low', 'close']].to_string(index=False)

# 4. Prompt tayar karna (Sirf Decision ke liye)
prompt = f"""
You are an expert Forex trading AI bot. Here is the recent 1-hour candlestick price data for {symbol}:

{data_summary}

Current Market Price is approximately: {current_price:.5f}

Analyze this price action and technical structure. Give me ONLY your trading decision in this exact format:
Decision: [BUY / SELL / HOLD]
Reason: [Brief explanation of your technical analysis]
"""

# 5. Local Ollama Model ko call karna
print("Local AI (Llama 3.2) market analyze kar raha hai...")
response = ollama.chat(model='llama3.2', messages=[
    {
        'role': 'user',
        'content': prompt,
    },
])

ai_output = response['message']['content']

# 6. Python khud accurate SL aur TP calculate karega
pip_value = 0.0001
sl_pips = 10  # 30 pips Stop Loss
tp_pips = 40  # 40 pips Take Profit

# AI response se decision nikalna
decision = "HOLD"
if "BUY" in ai_output.upper():
    decision = "BUY"
    sl = current_price - (sl_pips * pip_value)
    tp = current_price + (tp_pips * pip_value)
elif "SELL" in ai_output.upper():
    decision = "SELL"
    sl = current_price + (sl_pips * pip_value)
    tp = current_price - (tp_pips * pip_value)
else:
    sl = 0.0
    tp = 0.0

# 7. Final Output Print karna
print("\n--- LOCAL AI TRADING DECISION ---")
print(ai_output)
print("\n--- AUTOMATED PYTHON RISK MANAGEMENT ---")
print(f"Current Price : {current_price:.5f}")
print(f"Final Decision: {decision}")
if decision != "HOLD":
    print(f"Stop Loss     : {sl:.5f}")
    print(f"Take Profit   : {tp:.5f}")