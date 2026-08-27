"""
=========================================================
MT5 Connection Test Script
=========================================================
Maqsad: Yeh confirm karna ke Python, MetaTrader 5 (MT5)
terminal ke sath theek se connect ho raha hai ya nahi, aur
agar ho raha hai to EUR/USD ka live Bid/Ask price nikalna.

Zaroori Cheezein (Prerequisites):
1. Yeh script sirf Windows par chalti hai — MetaTrader5
   python package sirf Windows OS support karta hai (yeh
   MT5 terminal ke sath directly IPC se baat karta hai).
2. MT5 terminal aapke PC par installed ho aur open ho.
3. Kisi bhi broker account (demo ya live) se terminal mein
   login kiya ho.
4. Terminal ke toolbar mein "Algo Trading" button ON ho.
5. Package install ho chuka ho:  pip install MetaTrader5
=========================================================
"""

import MetaTrader5 as mt5
from datetime import datetime

# ---------------------------------------------------------
# STEP 1: MT5 terminal ke sath connection establish karna
# ---------------------------------------------------------
# initialize() function already chal rahi MT5 terminal ko
# dhoond kar us se connect ho jata hai (agar terminal band ho
# to standard install location se khud launch karne ki
# koshish bhi karta hai).
if not mt5.initialize():
    print("Connection FAIL ho gayi.")
    print("Error Code:", mt5.last_error())
    quit()

print("MT5 ke sath connection successfully qaim ho gaya!\n")

# ---------------------------------------------------------
# STEP 2: Terminal aur account ki info (sirf confirmation ke liye)
# ---------------------------------------------------------
# Yeh dikhata hai ke hum sahi terminal/account se judy hain.
# Agar terminal mein koi account login nahi, to account_info()
# None wapis karega — tick data phir bhi mil sakta hai.
print("Terminal Info:", mt5.terminal_info())
print("Account Info :", mt5.account_info())
print()

# ---------------------------------------------------------
# STEP 3: Jis symbol ka price chahiye uska naam set karna
# ---------------------------------------------------------
symbol = "EURUSD"

# Check karo ke yeh symbol terminal ko pata bhi hai ya nahi
symbol_info = mt5.symbol_info(symbol)

if symbol_info is None:
    print(f"'{symbol}' symbol nahi mila.")
    print("(Kuch brokers ke yahan naam thora mukhtalif hota hai,")
    print(" misal ke taur par 'EURUSD.a' ya 'EURUSDm'. MT5 ke")
    print(" Market Watch mein asal naam check kar lein.)")
    mt5.shutdown()
    quit()

# Agar symbol Market Watch window mein visible nahi hai,
# to usay wahan enable kar dete hain — tab hi live tick milta hai
if not symbol_info.visible:
    print(f"'{symbol}' Market Watch mein visible nahi tha, enable kar rahe hain...")
    mt5.symbol_select(symbol, True)

# ---------------------------------------------------------
# STEP 4: Live tick (Bid/Ask) fetch karna
# ---------------------------------------------------------
tick = mt5.symbol_info_tick(symbol)

if tick is None:
    print(f"'{symbol}' ka live tick data nahi mil saka.")
else:
    # tick.time UNIX timestamp (seconds) mein hota hai,
    # isay normal parhne-layak waqt mein convert kar rahe hain
    readable_time = datetime.fromtimestamp(tick.time)

    print(f"--- {symbol} Live Price ---")
    print(f"Time   : {readable_time}")
    print(f"Bid    : {tick.bid}")
    print(f"Ask    : {tick.ask}")
    print(f"Spread : {round(tick.ask - tick.bid, 5)}")

# ---------------------------------------------------------
# STEP 5: MT5 se connection band karna
# ---------------------------------------------------------
# Har script ke akhir mein shutdown() zaroor call karein,
# taake terminal ke sath connection saaf tareeqe se close ho.
mt5.shutdown()
