import yfinance as yf
import pandas as pd
from pathlib import Path
import time

# =========================
# CONFIG
# =========================
START_DATE = "2015-01-01"
END_DATE = "2025-01-01"
SLEEP_TIME = 1  # seconds between requests

# Data folder
DATA_DIR = Path(__file__).resolve().parent.parent / "data"
DATA_DIR.mkdir(exist_ok=True)

# Nifty 50 stocks (yfinance format)
NIFTY50 = [
    "ADANIENT.NS","ADANIPORTS.NS","APOLLOHOSP.NS","ASIANPAINT.NS","AXISBANK.NS",
    "BAJAJ-AUTO.NS","BAJFINANCE.NS","BAJAJFINSV.NS","BPCL.NS","BHARTIARTL.NS",
    "BRITANNIA.NS","CIPLA.NS","COALINDIA.NS","DIVISLAB.NS","DRREDDY.NS",
    "EICHERMOT.NS","GRASIM.NS","HCLTECH.NS","HDFCBANK.NS","HDFCLIFE.NS",
    "HEROMOTOCO.NS","HINDALCO.NS","HINDUNILVR.NS","ICICIBANK.NS","ITC.NS",
    "INDUSINDBK.NS","INFY.NS","JSWSTEEL.NS","KOTAKBANK.NS","LT.NS",
    "M&M.NS","MARUTI.NS","NTPC.NS","NESTLEIND.NS","ONGC.NS",
    "POWERGRID.NS","RELIANCE.NS","SBILIFE.NS","SBIN.NS","SUNPHARMA.NS",
    "TCS.NS","TATACONSUM.NS","TATAMOTORS.NS","TATASTEEL.NS","TECHM.NS",
    "TITAN.NS","ULTRACEMCO.NS","UPL.NS","WIPRO.NS"
]

# =========================
# DOWNLOAD FUNCTION
# =========================
def download_stock(symbol):
    try:
        print(f"Downloading {symbol}...")

        df = yf.download(
            symbol,
            start=START_DATE,
            end=END_DATE,
            interval="1d",
            progress=False
        )

        # Skip empty data
        if df.empty: # type: ignore
            print(f"❌ No data for {symbol}")
            return

        # Fix multi-index (yfinance issue)
        df.columns = df.columns.get_level_values(0) # type: ignore

        # Reset index
        df.reset_index(inplace=True) # type: ignore

        # Rename columns
        df.rename(columns={ # type: ignore
            "Date": "datetime",
            "Open": "open",
            "High": "high",
            "Low": "low",
            "Close": "close",
            "Volume": "volume"
        }, inplace=True)

        # Sort (important for backtesting)
        df = df.sort_values("datetime") # type: ignore

        # Save CSV
        file_name = symbol.replace(".NS", "")
        file_path = DATA_DIR / f"{file_name}.csv"
        df.to_csv(file_path, index=False)

        print(f"✅ Saved: {file_name}.csv")

    except Exception as e:
        print(f"⚠️ Error with {symbol}: {e}")


# =========================
# MAIN LOOP
# =========================
def main():
    print("Starting Nifty 50 download...\n")

    for symbol in NIFTY50:
        download_stock(symbol)
        time.sleep(SLEEP_TIME)

    print("\n🎯 Download completed!")


# =========================
# RUN
# =========================
if __name__ == "__main__":
    main()