import os
import requests
from dotenv import load_dotenv


def get_price(coin_id: str, currency:str="usd") -> float:
    """
    get_price of any inputted cryptocurrency
    """
    url = "https://api.coingecko.com/api/v3/simple/price"
    params =  {
        'ids': coin_id,
        'vs_currencies': currency
    }


    #apiKey = os.getenv("Gecko-Api-Key")
    #headers = { 'x-cg-demo-api-key': apiKey }

    try:

        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        return data[coin_id][currency]

    except Exception as e:
        print(f"Error catching price: {e}")
        return -1.0
    
    

    return 0.0




bitcoin_price =get_price('bitcoin')
print(f"Bitcoin: ${bitcoin_price:,.2f}")

ethereum_price = get_price('ethereum')
print(f"Ethereum: ${ethereum_price:,.2f}")

solana_price = get_price('solana')
print(f"Solana: ${solana_price:,.2f}")
