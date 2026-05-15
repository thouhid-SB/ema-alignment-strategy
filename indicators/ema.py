import pandas as pd

def calculate_ema(stock_name):
    file_path = f"data/{stock_name}.csv"
    df = pd.read_csv(file_path)
    
    df['EMA_10'] = df['close'].ewm(span=10, adjust=False).mean()
    df['EMA_20'] = df['close'].ewm(span=20, adjust=False).mean()
    df['EMA_50'] = df['close'].ewm(span=50, adjust=False).mean()
    return df
