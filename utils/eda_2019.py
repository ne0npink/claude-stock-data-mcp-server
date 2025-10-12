import zipfile
with zipfile.ZipFile('data/raw_data/NASDAQ_2019.zip', 'r') as zip_ref:
    zip_ref.extractall('../data/')
print("Unzipped the NASDAQ_2019.zip file")