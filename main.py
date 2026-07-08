from src.data_loader import get_data
from src.strategies import momentum_strategy

data = get_data ("AAPL","2020-01-01", "2025-01-01")
print(data.head())#shows the first five rows  of the dataframe

data = momentum_strategy(data)

print(data.head(60))