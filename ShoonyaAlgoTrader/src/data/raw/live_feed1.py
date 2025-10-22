import os
import yaml
import pandas as pd
from datetime import datetime
from NorenRestApi import NorenApi
from time import sleep

# --- Load Config ---
CONFIG_PATH = os.path.join(os.path.dirname(__file__), "../../config/Trading_Symbol1.yaml")
with open(CONFIG_PATH, "r") as f:
    cfg = yaml.safe_load(f)

EXCHANGE = cfg["exchange"]
SYMBOL = cfg["symbol"]
EXPIRY = cfg["expiry"]
INSTRUMENT = cfg["instrument"]
OPT_TYPE = cfg["option_type"]
STRIKE_STEP = cfg["strike_step"]
STRIKE_COUNT = cfg["no_of_strikes_atm"]

# --- Initialize Shoonya API ---
api = NorenApi()
# Replace with your valid credentials or load from env vars
user, pwd, factor2, vc, app_key, imei = "user", "password", "otp", "vc", "appkey", "imei"
api.login(user, pwd, factor2, vc, app_key, imei)

# --- Function: get ATM and generate option symbols ---
def generate_symbols():
    quote = api.get_quotes(exchange=EXCHANGE, token="26009")  # BANKNIFTY spot token
    spot_price = float(quote["lp"])
    atm_strike = round(spot_price / STRIKE_STEP) * STRIKE_STEP

    strikes = [
        atm_strike + i * STRIKE_STEP
        for i in range(-STRIKE_COUNT, STRIKE_COUNT + 1)
    ]

    symbols = [
        f"{INSTRUMENT}{SYMBOL}{EXPIRY}{str(strike)}{OPT_TYPE}"
        for strike in strikes
    ]

    return symbols, spot_price

# --- Function: fetch and save data_sto ---
def run_feed():
    csv_path = os.path.join(os.path.dirname(__file__), "../../data_sto/live_feeds/Live_Feed1.csv")

    while True:
        symbols, spot = generate_symbols()
        records = []
        for sym in symbols:
            try:
                quote = api.get_quotes(exchange=EXCHANGE, tradingsymbol=sym)
                quote["symbol"] = sym
                quote["spot_price"] = spot
                quote["timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                records.append(quote)
            except Exception as e:
                print(f"Error fetching {sym}: {e}")

        if records:
            df = pd.DataFrame(records)
            df.to_csv(csv_path, mode="a", header=not os.path.exists(csv_path), index=False)
            print(f"Updated feed at {datetime.now()} | {len(records)} rows")

        sleep(2)  # fetch every 2 seconds (adjust as needed)

if __name__ == "__main__":
    run_feed()
