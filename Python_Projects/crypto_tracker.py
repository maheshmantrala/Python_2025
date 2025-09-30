import requests
import time

# Retry decorator
def retry(max_attempts):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"Attempt {attempt} failed: {e}")
                    time.sleep(2)
            return "All attempts failed"
        return wrapper
    return decorator

# Get Bitcoin & Ethereum price
@retry(3)
def get_crypto_price():
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd"
    response = requests.get(url, timeout=5)
    data = response.json()
    
    btc_price = data["bitcoin"]["usd"]
    eth_price = data["ethereum"]["usd"]
    
    return f"💰 Bitcoin: ${btc_price} | Ethereum: ${eth_price}"

# Run program
if __name__ == "__main__":
    while True:
        print(get_crypto_price())
        time.sleep(10)  # fetch every 10 seconds
