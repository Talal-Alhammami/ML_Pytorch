import pandas as pd
import numpy as np
import sys

""" Glossary
Below is the summary of all the functions and methods that you learned in this lesson:

Category: Initialization and Utility
Function/Method	Description
pandas.read_csv(relative_path_to_file)(opens in a new tab)	Reads a comma-separated values (csv) file present at relative_path_to_file and loads it as a DataFrame
pandas.DataFrame(data)(opens in a new tab)	Returns a 2-D heterogeneous tabular data. Note: There are other optional arguments as well that you can use to create a dataframe.
pandas.Series(data, index)(opens in a new tab)	Returns 1-D ndarray with axis labels
pandas.Series.shape
pandas.DataFrame.shape	Returns a tuple representing the dimensions
pandas.Series.ndim
pandas.DataFrame.ndim	Returns the number of the dimensions (rank). It will return 1 in case of a Series
pandas.Series.size
pandas.DataFrame.size	Returns the number of elements
pandas.Series.values	Returns the data available in the Series
pandas.Series.index	Returns the indexes available in the Series
pandas.DataFrame.isnull()(opens in a new tab)	Returns a same sized object having True for NaN elements and False otherwise.
pandas.DataFrame.count(axis)(opens in a new tab)	Returns the count of non-NaN values along the given axis. If axis=0, it will count down the dataframe, meaning column-wise count of non-NaN values.
pandas.DataFrame.head([n])(opens in a new tab)	Return the first n rows from the dataframe. By default, n=5.
pandas.DataFrame.tail([n])(opens in a new tab)	Return the last n rows from the dataframe. By default, n=5. Supports negative indexing as well.
pandas.DataFrame.describe()(opens in a new tab)	Generate the descriptive statistics, such as, count, mean, std deviation, min, and max.
pandas.DataFrame.min()(opens in a new tab)	Returns the minimum of the values along the given axis.
pandas.DataFrame.max()(opens in a new tab)	Returns the maximum of the values along the given axis.
pandas.DataFrame.mean()(opens in a new tab)	Returns the mean of the values along the given axis.
pandas.DataFrame.corr()(opens in a new tab)	Compute pairwise correlation of columns, excluding NA/null values.
pandas.DataFrame.rolling(windows)(opens in a new tab)	Provide rolling window calculation, such as pandas.DataFrame.rolling(15).mean() for rolling mean over window size of 15.
pandas.DataFrame.loc[label](opens in a new tab)	Access a group of rows and columns by label(s)
pandas.DataFrame.groupby(mapping_function)(opens in a new tab)	Groups the dataframe using a given mapper function or or by a Series of columns.
Category: Manipulation
Function/Method	Description
pandas.Series.drop(index)(opens in a new tab)	Drops the element positioned at the given index(es)
pandas.DataFrame.drop(labels)(opens in a new tab)	Drop specified labels (entire columns or rows) from the dataframe.
pandas.DataFrame.pop(item)(opens in a new tab)	Return the item and drop it from the frame. If not found, then raise a KeyError.
pandas.DataFrame.insert(location, column, values)(opens in a new tab)	Insert column having given values into DataFrame at specified location.
pandas.DataFrame.rename(dictionary-like)(opens in a new tab)	Rename label(s) (columns or row-indexes) as mentioned in the dictionary-like
pandas.DataFrame.set_index(keys)(opens in a new tab)	Set the DataFrame's row-indexes using existing column-values.
pandas.DataFrame.dropna(axis)(opens in a new tab)	Remove rows (if axis=0) or columns (if axis=1) that contain missing values.
pandas.DataFrame.fillna(value, method, axis)(opens in a new tab)	Replace NaN values with the specified value along the given axis, and using the given method (‘backfill’, ‘bfill’, ‘pad’, ‘ffill’, None)
pandas.DataFrame.interpolate(method, axis)(opens in a new tab)	Replace the NaN values with the estimated value calculated using the given method along the given axis. """

""" groceries = pd.Series(data=[30, 6, 'yes', 'no'], index=['eggs','apple','milk','bread'])
 """""" print(groceries) """
""" print("Groceries has shape", groceries.shape)
print("Groceries has Dimention", groceries.ndim)
print("Groceries has size", groceries.size, "elements")
print("the data in Groceries is:", groceries.values)
print("the index in Groceries is:", groceries.index)
x = "bananas" in groceries
y = "eggs" in groceries
print(x,"\n",y) """
""" print(groceries["eggs"])
print(groceries[["bread","milk"]])
print(groceries.loc[['eggs','apple']])
print(groceries.iloc[[0,1]])
print(groceries.iloc[[-1]]) """
""" groceries['eggs'] = 2
groceries.drop('apple', inplace=True)
print(groceries) """
""" fruits = pd.Series([10,6,3],['apples','oranges','bananas'])
fru = fruits.iloc[0] + 2
frui=fruits[['apples','bananas']]*2
print(frui)
print(fruits) """

#items = {'Alice':pd.Series([40,110,500,45],index=['book','glasses','bike','pants']),'Bob':pd.Series([245,25,55],index=['bike','pants','watch'])}
#print(type(items))
#print(items)
""" shopping_carts = pd.DataFrame(items)
bob_shopping_carts = pd.DataFrame(items, columns=['Bob'])
Alice_shopping_carts = pd.DataFrame(items, columns=['Alice'])
sel_shopping_carts = pd.DataFrame(items, index=['pants','book'])
alice_sel_shopping_carts = pd.DataFrame(items, index=['glasses','bike'], columns=['Alice'])
print(alice_sel_shopping_carts) """

#data = {'Floats':[4.5,8.2,9.6], 'integer':[1,2,3]}
#print(pd.DataFrame(data, index=['label1','label2','label3']))

""" items2 = [{'bikes': 20, 'pants': 30, 'watches': 35}, 
          {'watches': 10, 'glasses': 50, 'bikes': 15, 'pants':5}] """
#a_b =pd.DataFrame(items2, index=['A','B'])
#print(a_b.loc['A'])
""" a_b['shirts'] = [15,2]
a_b['suits'] = a_b['shirts'] + a_b['pants']
c1 = [{'bikes': 20, 'pants': 30, 'watches': 35, 'glasses':4}]
c = pd.DataFrame(c1, ['C'])
a_b = pd.concat([a_b,c])
a_b['new_watches'] = a_b['watches'][1:]
a_b.insert(5,'shoes',[8,5,0] )
#a_b.pop('new_watches')
#new_abc = a_b.drop(['watches','shoes'], axis=1)
#new_abc = a_b.drop(['B','C'], axis=0)
new_abc = a_b.rename(columns={'bikes':'hats'})
new_abc= a_b.rename(index={'A':'new A'})
new_abc = a_b.set_index('pants')
print(a_b, new_abc) """
#print(a_b)
""" print(shopping_carts.index)
print(shopping_carts.values)
print(shopping_carts.shape)
print(shopping_carts.ndim)
print(shopping_carts.size)
 """

#print(shopping_carts)
#data = {'Alice':pd.Series([40,110,500,45]),'Bob':pd.Series([245,25,55])}
#df = pd.DataFrame(data)
#print(df)

""" items2 = [{'bikes': 20, 'pants': 30, 'watches': 35, 'shirts': 15, 'shoes':8, 'suits':45},
          {'watches': 10, 'glasses': 50, 'bikes': 15, 'pants':5, 'shirts': 2, 'shoes':5, 'suits':7},
          {'bikes': 20, 'pants': 30, 'watches': 35, 'glasses': 4, 'shoes':10}]
store_items = pd.DataFrame(items2, index=['store1','store2','store3']) """
#x = store_items.isnull().sum().sum()
#x = store_items.count()
#x = store_items.dropna(axis=0)
#x = store_items.dropna(axis=1)
#x = store_items.fillna(0)
#x = store_items.ffill(axis=1)
#x = store_items.bfill(axis=1)
#x = store_items.bfill(axis=1)
#x = store_items.interpolate(methode='linear', axis=0)
#print(x)
#print(store_items)
#import os
#print(os.getcwd())
google_stock = pd.read_csv('./GOOG.csv')

#google_stock = pd.read_csv("C:/Users/d5w05qa/ML_pytorch/Pandas/GOOG.csv")
#print(type(google_stock))
#print(google_stock.shape)
#print(google_stock.size)
#print(google_stock)
#

#print(google_stock.head(3))

#print(google_stock.tail(2))
#print(google_stock.isnull().any() )# find a NAN value

#print(google_stock.describe())
#print(google_stock['Adj Close'].describe())

#sys.exit()

#print(google_stock.max())
#print(google_stock['Close'].min())
#print(google_stock.mean(numeric_only=True))
#print(google_stock.corr(numeric_only=True))

data = pd.read_csv('./fake_company.csv')
#print(data.groupby(['Year'])['Salary'].sum())
print(data.groupby(['Name','Department'])['Salary'].sum())