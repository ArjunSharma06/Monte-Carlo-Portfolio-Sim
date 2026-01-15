import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import datetime as dt
import yfinance as yf

def get_data(stocks,start,end):
    stockdata = yf.download(stocks, start=start, end=end)['Close']
    returns = stockdata.pct_change()
    meanreturns =  returns.mean()
    covmatrix = returns.cov()
    return meanreturns, covmatrix

stocklist = ['GOOG']
            #  , 'NVDA', 'ARM', 'AAPL', 'GOOGL', 'FTNT']
stocks = stocklist
enddate = dt.datetime.now()
startdate = enddate - dt.timedelta(days=300)

meanreturns, covmatrix = get_data(stocks, startdate, enddate)

weights = np.random.random(len(meanreturns))
weights /= np.sum(weights)
mc_sims = 10000 #kitne sims run krne hain
T = 20 # future sims days
meanM = np.full(shape=(T, len(weights)), fill_value=(meanreturns))
meanM = meanM.T
portfolio_sims = np.full(shape=(T, mc_sims), fill_value=0.0)

initialportfolio = 1000
for m in range(mc_sims):
   Z = np.random.normal(size=(T, len(weights)))
   L = np.linalg.cholesky(covmatrix)
   dailyreturns = meanM + np.inner(L, Z)
   portfolio_sims[:, m] = np.cumprod(np.inner(weights, dailyreturns.T)+1) * initialportfolio
 
plt.plot(portfolio_sims)
plt.ylabel('Portfolio Value')
plt.xlabel('Days')
plt.title('Monte Carlo Simulation of Portfolio Value')
plt.show()
