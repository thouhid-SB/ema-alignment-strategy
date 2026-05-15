import os
import pandas as pd

from indicators.ema import calculate_ema
from strategies.ema_alignment import run_strategy


# =========================
# LOAD ALL STOCK NAMES
# =========================

stock_files = os.listdir("data")

stocks = []

for file in stock_files:

    if file.endswith(".csv"):

        stock_name = file.replace(".csv", "")

        stocks.append(stock_name)


# =========================
# RUN STRATEGY ON ALL STOCKS
# =========================

all_trades = []


for stock in stocks:

    print(f"Running strategy on {stock}...")

    try:

        # LOAD DATA + EMA
        df = calculate_ema(stock)

        # RUN STRATEGY
        trades = run_strategy(df)

        # ADD STOCK NAME TO EACH TRADE
        for trade in trades:

            trade["Stock"] = stock

            all_trades.append(trade)

    except Exception as e:

        print(f"Error processing {stock}: {e}")


# =========================
# CREATE REPORT DATAFRAME
# =========================

report_df = pd.DataFrame(all_trades)


# SAVE CSV
report_df.to_csv("combined_trade_report.csv", index=False)


# =========================
# PERFORMANCE ANALYTICS
# =========================

wins = report_df[report_df["PnL"] > 0]

losses = report_df[report_df["PnL"] <= 0]


total_trades = len(report_df)

win_rate = (len(wins) / total_trades) * 100


average_win = wins["PnL %"].mean()

average_loss = losses["PnL %"].mean()


best_trade = report_df["PnL %"].max()

worst_trade = report_df["PnL %"].min()


max_profit = report_df["PnL"].max()

max_loss = report_df["PnL"].min()


net_profit = report_df["PnL"].sum()


# =========================
# PRINT REPORT
# =========================

print("\n===== COMBINED STRATEGY REPORT =====\n")

print(f"Stocks Tested: {len(stocks)}")

print(f"Total Trades: {total_trades}")

print(f"Win Rate: {win_rate:.2f}%")

print(f"Average Win: {average_win:.2f}%")

print(f"Average Loss: {average_loss:.2f}%")

print(f"Best Trade: {best_trade:.2f}%")

print(f"Worst Trade: {worst_trade:.2f}%")

print(f"Max Profit: {max_profit:.2f}")

print(f"Max Loss: {max_loss:.2f}")

print(f"Net Profit: {net_profit:.2f}")


print("\ncombined_trade_report.csv generated successfully.\n")