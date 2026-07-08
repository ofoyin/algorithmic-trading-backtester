def momentum_strategy(data):
    #calacu;ate the 50 day moving day average 
    data["MA50"] = (data["Close"].rolling(50).mean()) # creates a new column for the data which is ma50, data["close"] choses the close price column 
    data["Signal"] = 0 # default is 0 so hold cash 
    # generate buy signal
    data.loc[data["Close"] > data["MA50"], "Signal"] = 1 # locate where the closing price is greater than the moving avegae and hange teh signal to 1 
    return data