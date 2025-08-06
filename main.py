import pandas as pd

try:
    df=pd.read_csv('data.csv')
    print('Data loaded successfully')
    print(df.head())
except FileNotFoundError:
    print('Data.csv not found')
