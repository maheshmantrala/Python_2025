# weather.py
import requests
import time

def retry(max_attempts):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"Attempt {attempt} failed: {e}")
                    print("Retrying....") 
                    time.sleep(2) 
                    # wait 2 seconds before retrying
            return "please check your internet connection and try again later or check the city name"
        return wrapper
    return decorator

# ----------------------------
# Weather function
# ----------------------------
@retry(3)  # retry 3 times if API call fails
def get_weather(city):
    API_KEY = "fb9ec817a9a71f14aded844af9ae1ae2"  # replace with your OpenWeather API key
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    
    response = requests.get(url, timeout=5)  # call API
    data = response.json()
    
    if response.status_code != 200:
        raise Exception(data.get("message", "API error"))  # retry if error
    
    temp = data["main"]["temp"]
    desc = data["weather"][0]["description"]
    humidity = data["main"]["humidity"]
    wind_speed = data["wind"]["speed"]
    
    return f"Weather in {city}:\nTemperature: {temp}°C\nDescription: {desc}\nHumidity: {humidity}%\nWind Speed: {wind_speed} m/s"


# Example usage
if __name__ == "__main__":      
    city = input("Enter city name: ")
    print(get_weather(city))    
