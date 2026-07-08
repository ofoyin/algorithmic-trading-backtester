import yfinance as yf 

def get_data(ticker, start, end): #ticker is the symbol of the stock, start and end are the dates 
    data = yf.download(ticker, start=start, end=end)
    return data 