import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import yfinance as yf
#tester = yf.download("GOOGL", period = "1y")
#print(tester.head())

stocks = ["AAPL", "GOOGL", "NVDA", "JPM", "SPY"]
print(stocks)
data = yf.download(stocks, period="1y")

print(data.head())

prices = data["Close"].dropna()
print(prices.head())

returns = prices.pct_change().dropna()
print(returns.head())

average_daily_returns= returns.mean() * 100
risk=returns.std() *100

total_returns = (prices.iloc[-1] / prices.iloc[0] - 1) * 100

print("")
print("Average Daily Return Percent: ")
print(average_daily_returns)
print("")
print("Risk %: ")
print(risk)
print("")
print("Total Return (%):")
print(total_returns)

results = pd.DataFrame({"Average Daily Return %":average_daily_returns, "Risk %: " : risk, "Total Return %" : total_returns})

print("")
print("Stock Risk and Returns Summary:")
print(results)

#Graph of risk vs return 

plt.scatter(risk, average_daily_returns)

for stock in stocks:
    plt.annotate(stock,(risk[stock], average_daily_returns[stock]))

plt.xlabel("Risk %")
plt.ylabel("Average Daily Return %")
plt.title("Stock Risk vs. Return")
plt.show()

#Normalized Performance Chart
normalized_prices = prices/prices.iloc[0]*100
normalized_prices.plot()
plt.title("Growth of a $100 Investment")
plt.xlabel("Date")
plt.ylabel("Investment Value $")
plt.show()

#histograms
plt.figure(figsize=(8, 5))
plt.hist(returns["AAPL"]*100, bins=30)
plt.title("Distribution of AAPL Daily Returns")
plt.xlabel("Daily Returns %")
plt.ylabel("Frequency")

plt.show()

#Correleation matrix
correlation= returns.corr()
print(" ")
print("Correlation Matrix: ")
print(correlation)

#Correleation heatmap
plt.figure(figsize=(7,5))
plt.imshow(correlation)
plt.xticks(range(len(stocks)), stocks)
plt.yticks(range(len(stocks)), stocks)
for x in range(len(stocks)):
    for y in range(len(stocks)):
        plt.text(y, x, f"{correlation.iloc[x, y]:.2f}",
             ha="center", va="center", color="white")
plt.colorbar()
plt.title("Stock Return Correlation")
plt.show()

annual_return = returns.mean()*252
annual_risk = returns.std()*np.sqrt(252)
sharpe_ratio = annual_return/annual_risk
print("")
print("Sharpe Ratio: ")
print(sharpe_ratio)

max = prices.cummax()
drawdown = (prices-max)/max
max_drawdown = drawdown.min()*100
print("")
print("Maximum Drawdown (%): ")
print(max_drawdown)

market_returns = returns["SPY"]
beta = returns.cov()["SPY"]/market_returns.var()
print("")
print("Beta vs. SPY: ")
print(beta)

annualized_return=returns.mean()*252*100
annualized_volatility = returns.std()*np.sqrt(252)*100
print("")
print("Annualized Return %")
print(annualized_return)

print("")
print("Annualized Volatility %")
print(annualized_volatility)


results = pd.DataFrame({ "Average Daily Return (%)": average_daily_returns, "Risk (%)": risk,  "Total Return (%)": total_returns, "Sharpe Ratio": sharpe_ratio, "Maximum Drawdown (%)": max_drawdown, "Beta": beta, "Annualized Return (%)": annualized_return,  "Annualized Volatility (%)": annualized_volatility})
print("")
print("Stock Risk and Return Summary:")
print(results)

highest_return = total_returns.idxmax()
highest_risk = risk.idxmax()
best_sharpe = sharpe_ratio.idxmax()
worst_drawdown = max_drawdown.idxmin()
print("")
print("Highest Total Return: ", highest_return)
print("Highest Risk: ", highest_risk)
print("Best Sharpe Ratio: ", best_sharpe)
print("Worst Maximum Drawdown: ", worst_drawdown)

print("")
print("Summary:")
print("The stock with the highest total return was", highest_return)
print("The stock with the highest risk was", highest_risk)
print("The stock with the best Sharpe Ratio was", best_sharpe)
print("The stock with the worst drawdown was", worst_drawdown)

