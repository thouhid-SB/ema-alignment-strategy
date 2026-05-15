def run_strategy(df):

    in_trade = False

    trades = []

    for i in range(1, len(df)):

        current = df.iloc[i]
        previous = df.iloc[i - 1]

        current_alignment = (
            current["EMA_10"] >
            current["EMA_20"] >
            current["EMA_50"]
        )

        previous_alignment = (
            previous["EMA_10"] >
            previous["EMA_20"] >
            previous["EMA_50"]
        )

        # ENTRY
        if not in_trade:

            if current_alignment and not previous_alignment:

                in_trade = True

                trades.append({

                    "Entry Datetime": current["datetime"],

                    "Entry Price": current["close"]

                })

        # EXIT
        else:

            if current["EMA_10"] <= current["EMA_20"]:

                in_trade = False

                entry_price = trades[-1]["Entry Price"]

                exit_price = current["close"]

                pnl = exit_price - entry_price

                pnl_percent = (
                    (exit_price - entry_price)
                    / entry_price
                ) * 100

                trades[-1]["Exit Datetime"] = current["datetime"]

                trades[-1]["Exit Price"] = exit_price

                trades[-1]["PnL"] = pnl

                trades[-1]["PnL %"] = pnl_percent

    return trades