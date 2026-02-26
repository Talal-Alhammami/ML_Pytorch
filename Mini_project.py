# We import pandas into Python
#import matplotlib_inline
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import sys 

numbers = [
              [34, 63, 88, 71, 29],
              [90, 78, 51, 27, 45],
              [63, 37, 85, 46, 22],
              [51, 22, 34, 11, 18]
           ]

# def mean(num_list):
#     return sum(num_list) / len(num_list)

# Replace the function above with a lambda expression below
mean1 = lambda num_list: sum(num_list) / len(num_list)
averages = list(map(mean1, numbers))
correct_answer = [57.0, 58.2, 50.6, 27.2]


#print(averages)
### Notebook grading
correct_answer = [57.0, 58.2, 50.6, 27.2]
if 'mean' in locals():
    print("❌ Your solution should not include the `mean` function.")
elif averages == correct_answer:
    print("✅ Nice work! You can view my solution on the next page.")
elif type(averages) != list:
    print("❌ Not quite! Did you convert the output of `map` to a list?")
else:
    print(f"❌ Not quite! The value of `averages` should be {correct_answer}")

sys.exit()
# We load the Google stock data into a DataFrame
google_stock = pd.read_csv('./GOOG.csv')

# We load the Apple stock data into a DataFrame
apple_stock = pd.read_csv('./AAPL.csv')

# We load the Amazon stock data into a DataFrame
amazon_stock = pd.read_csv('./AMZN.csv')

""" print(google_stock.head())
print(apple_stock.head())
print(amazon_stock.head()) """

# We create calendar dates between '2000-01-01' and  '2016-12-31'
dates = pd.date_range('2000-01-01', '2016-12-31')
# We create and empty DataFrame that uses the above dates as indices
all_stocks = pd.DataFrame(index = dates)
#print(all_stocks.head())

# Change the Adj Close column label to Google
google_stock = google_stock.rename(columns={'Adj Close':'Google'})
# Change the Adj Close column label to Apple
#print(google_stock.head())
#sys.exit()
apple_stock = apple_stock.rename(columns={'Adj Close':'Apple'})
# Change the Adj Close column label to Amazon
amazon_stock = amazon_stock.rename(columns={'Adj Close':'Amazon'})
""" print(google_stock.head())
print(apple_stock.head())
print(amazon_stock.head()) """
# clean data
google_stock = google_stock[['Date','Google']]
google_stock['Date'] = pd.to_datetime(google_stock['Date'])
google_stock = google_stock.set_index('Date')
#print(google_stock.head())

apple_stock = apple_stock[['Date','Apple']]
apple_stock['Date'] = pd.to_datetime(apple_stock['Date'])
apple_stock = apple_stock.set_index('Date')
#print(apple_stock.head())

amazon_stock = amazon_stock[['Date','Amazon']]
amazon_stock['Date'] = pd.to_datetime(amazon_stock['Date'])
amazon_stock = amazon_stock.set_index('Date')
#print(amazon_stock.head())
#sys.exit()


# We join the Google stock to all_stocks
all_stocks = all_stocks.join(google_stock)
all_stocks = all_stocks.join(apple_stock)
all_stocks = all_stocks.join(amazon_stock)

print(all_stocks.dropna(axis=0, inplace=True))
print(all_stocks.isna().sum())
#print(all_stocks['Google'].mean(), all_stocks['Apple'].mean(),all_stocks['Amazon'].mean())
#print(all_stocks['Google'].median(), all_stocks['Apple'].median(),all_stocks['Amazon'].median())
#print(all_stocks['Google'].std(), all_stocks['Apple'].std(),all_stocks['Amazon'].std())
#print("Google vs Apple:", all_stocks['Google'].corr(all_stocks['Apple']))
#print("Google vs Amazon:", all_stocks['Google'].corr(all_stocks['Amazon']))
#print("Apple vs Amazon:", all_stocks['Apple'].corr(all_stocks['Amazon']))

google_rolling = google_stock['Google'].rolling(150).mean()
#print(google_rolling.head(160))
plt.plot(all_stocks['Google'])

plt.plot(all_stocks['Apple'])
plt.plot(all_stocks['Amazon'])
plt.plot(google_rolling)
plt.legend(['Google Stock Price','Apple Stock Price','Amazon Stock Price', 'Rolling Mean'])
plt.show()