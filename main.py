import yfinance as yf
import pandas as pd

dat = yf.Ticker("GC")
print(dat.info)
pd.DataFrame(dat)