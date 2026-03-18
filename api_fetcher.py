import requests
class Crypto_Fetcher:
    def __init__(self,coin_name):
        self.coin= coin_name
    def fetcher_price (self):
        url = f'https://api.coingecko.com/api/v3/simple/price?ids={self.coin}&vs_currencies=usd'
        print('Fathom OS is connecting to the API')
        response= requests.get(url)
        if response.status_code == 200:
            data= response.json()
            print('[+] translation success')
            price= data[self.coin]['usd']
            print(f'[$$$] BREACH SUCCESS: live price of {self.coin} is ${price}')
        else:
            print(f'[-] FATHOM OS ERROR: Target server returned code: {response.status_code}')
target= input('enter your cryptocurrency name: ')
fetcher = Crypto_Fetcher(target)
fetcher.fetcher_price()