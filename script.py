import time
import requests
import os
from dotenv import load_dotenv

load_dotenv()

POLYGON_API_KEY = os.getenv('POLYGON_API_KEY')
print(POLYGON_API_KEY)

url = f'https://api.polygon.io/v3/reference/tickers?market=stocks&active=true&order=asc&limit=1000&sort=ticker&apiKey={POLYGON_API_KEY}'
response = requests.get(url)
tickers = []
data = response.json()

for ticker in data['results']:
    tickers.append(ticker)
while 'next_url' in data and data['next_url']:
    time.sleep(12)  # To respect rate limits
    response = requests.get(data['next_url'] + f'&apiKey={POLYGON_API_KEY}')
    data = response.json()
    for ticker in data['results']:
        tickers.append(ticker)

example_ticker = {'ticker': 'BAYAU', 
'name': 'Bayview Acquisition Corp Unit', 
'market': 'stocks', 
'locale': 'us', 
'primary_exchange': 'XNAS', 
'type': 'UNIT', 
'active': True, 
'currency_name': 'usd', 
'cik': '0001969475', 
'composite_figi': 'BBG01K7N3468', 
'share_class_figi': 'BBG01K7N3510', 
'last_updated_utc': '2025-09-15T06:04:58.614856411Z'}

# Output to csv
headers = example_ticker.keys()
with open('tickers.csv', 'w') as f:
    f.write(','.join(headers) + '\n')
    for ticker in tickers:
        f.write(','.join([str(ticker[key]) if key in ticker else '' for key in headers]) + '\n')            
print(len(tickers))
