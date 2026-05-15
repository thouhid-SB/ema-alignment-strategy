import plotly.graph_objects as go

def show_chart(df, stock_name):

    fig = go.Figure()

    # Candlestick chart
    fig.add_trace(
        go.Candlestick(
            x=df["datetime"],
            open=df["open"],
            high=df["high"],
            low=df["low"],
            close=df["close"],
            name="Price"
        )
    )

    # EMA lines
    fig.add_trace(
        go.Scatter(
            x=df["datetime"],
            y=df["EMA_10"],
            mode="lines",
            name="EMA 10"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=df["datetime"],
            y=df["EMA_20"],
            mode="lines",
            name="EMA 20"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=df["datetime"],
            y=df["EMA_50"],
            mode="lines",
            name="EMA 50"
        )
    )

    fig.update_layout(
        title=stock_name,
        xaxis_rangeslider_visible=False
    )

    fig.show()