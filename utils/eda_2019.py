import zipfile
with zipfile.ZipFile('data/raw_data/NASDAQ_2019.zip', 'r') as zip_ref:
    zip_ref.extractall('../data/')
print("Unzipped the NASDAQ_2019.zip file")

print('Total number of rows:', stock_df.shape[0])

stock_df.groupby(by = 'market').count()['symbol']

brka_open = stock_df.loc[stock_df['symbol'] == 'BRK.A'][['Open', 'Date']].sort_values(by='Open')
lowest_date = brka_open['Date'].iloc[0]
print('The date on which the stock BRK.A recorded its lowest open price:', lowest_date)

IBM_close = stock_df.loc[stock_df['symbol'] == 'IBM'][['Close', 'Date']].sort_values(by='Close', ascending=False)
highest_date = IBM_close['Date'].iloc[0]
print('The date on which the stock IMB recorded its highest close price:', highest_date)